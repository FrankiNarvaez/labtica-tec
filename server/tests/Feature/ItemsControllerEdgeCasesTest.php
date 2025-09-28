<?php

use App\Models\Item;
use Illuminate\Foundation\Testing\RefreshDatabase;

uses(RefreshDatabase::class);

describe('ItemsController Edge Cases', function () {
    
    describe('boundary value testing', function () {
        it('accepts minimum valid values', function () {
            // Arrange: Data with minimum valid values
            $itemData = [
                'name' => 'abcd', // exactly 4 characters (minimum)
                'description' => 'abcde', // exactly 5 characters (minimum)
                'price' => 0, // minimum price
                'stock' => 0 // minimum stock
            ];
            
            // Act: Make POST request
            $response = $this->postJson('/api/items', $itemData);
            
            // Assert: Should succeed
            $response->assertStatus(200);
            $this->assertDatabaseHas('items', $itemData);
        });

        it('accepts maximum valid name length', function () {
            // Arrange: Data with maximum name length (255 characters)
            $maxName = str_repeat('a', 255);
            $itemData = [
                'name' => $maxName,
                'description' => 'Valid description',
                'price' => 100.00,
                'stock' => 10
            ];
            
            // Act: Make POST request
            $response = $this->postJson('/api/items', $itemData);
            
            // Assert: Should succeed
            $response->assertStatus(200);
            $this->assertDatabaseHas('items', $itemData);
        });
    });

    describe('data type validation', function () {
        it('handles decimal prices correctly', function () {
            // Arrange: Item with decimal price
            $itemData = [
                'name' => 'Decimal Price Item',
                'description' => 'Testing decimal pricing',
                'price' => 19.99,
                'stock' => 5
            ];
            
            // Act: Create and retrieve item
            $response = $this->postJson('/api/items', $itemData);
            $response->assertStatus(200);
            
            $createdItem = json_decode($response->getContent(), true);
            
            // Assert: Price should be stored and retrieved correctly
            expect($createdItem['price'])->toBe(19.99);
        });

        it('converts string numbers to appropriate types', function () {
            // Arrange: Item data with string numbers
            $itemData = [
                'name' => 'String Numbers Item',
                'description' => 'Testing string number conversion',
                'price' => '25.50', // string price
                'stock' => '10' // string stock
            ];
            
            // Act: Make POST request
            $response = $this->postJson('/api/items', $itemData);
            
            // Assert: Should succeed and convert properly
            $response->assertStatus(200);
            
            $responseData = json_decode($response->getContent(), true);
            expect((float) $responseData['price'])->toBe(25.50);
            expect((int) $responseData['stock'])->toBe(10);
        });
    });

    describe('concurrent operations', function () {
        it('handles multiple items being created simultaneously', function () {
            // Arrange: Multiple item datasets
            $items = [
                [
                    'name' => 'Item One',
                    'description' => 'First item description',
                    'price' => 10.00,
                    'stock' => 5
                ],
                [
                    'name' => 'Item Two',
                    'description' => 'Second item description',
                    'price' => 15.00,
                    'stock' => 8
                ],
                [
                    'name' => 'Item Three',
                    'description' => 'Third item description',
                    'price' => 20.00,
                    'stock' => 12
                ]
            ];
            
            // Act: Create all items
            foreach ($items as $itemData) {
                $response = $this->postJson('/api/items', $itemData);
                $response->assertStatus(200);
            }
            
            // Assert: All items should exist in database
            foreach ($items as $itemData) {
                $this->assertDatabaseHas('items', $itemData);
            }
            
            // Verify total count
            expect(Item::count())->toBe(3);
        });
    });

    describe('large dataset handling', function () {
        it('handles pagination with large dataset efficiently', function () {
            // Arrange: Create a large number of items
            Item::factory()->count(50)->create();
            
            // Act: Request first page
            $response = $this->getJson('/api/items');
            
            // Assert: Should return paginated results efficiently
            $response->assertStatus(200);
            
            $responseData = json_decode($response->getContent(), true);
            expect($responseData['total'])->toBe(50);
            expect($responseData['data'])->toHaveCount(15); // Default per_page
            expect($responseData['last_page'])->toBe(4); // 50 items / 15 per page = 4 pages (rounded up)
        });

        it('can request specific page of results', function () {
            // Arrange: Create items for pagination
            Item::factory()->count(30)->create();
            
            // Act: Request second page
            $response = $this->getJson('/api/items?page=2');
            
            // Assert: Should return second page
            $response->assertStatus(200);
            
            $responseData = json_decode($response->getContent(), true);
            expect($responseData['current_page'])->toBe(2);
            expect($responseData['data'])->toHaveCount(15);
        });
    });

    describe('special characters handling', function () {
        it('handles special characters in name and description', function () {
            // Arrange: Item with special characters
            $itemData = [
                'name' => 'Special Item™ & Co.',
                'description' => 'Description with special chars: áéíóú, ñ, ç, and symbols: @#$%',
                'price' => 29.99,
                'stock' => 3
            ];
            
            // Act: Create item
            $response = $this->postJson('/api/items', $itemData);
            
            // Assert: Should handle special characters correctly
            $response->assertStatus(200);
            
            $responseData = json_decode($response->getContent(), true);
            expect($responseData['name'])->toBe('Special Item™ & Co.');
            expect($responseData['description'])->toBe('Description with special chars: áéíóú, ñ, ç, and symbols: @#$%');
        });
    });

    describe('performance and response format', function () {
        it('returns consistent JSON structure for all operations', function () {
            // Arrange: Create item for testing
            $item = Item::factory()->create();
            
            // Act & Assert: Test all endpoints return proper JSON
            
            // INDEX
            $indexResponse = $this->getJson('/api/items');
            $indexResponse->assertStatus(200);
            expect(json_decode($indexResponse->getContent()))->not->toBeNull();
            
            // SHOW
            $showResponse = $this->getJson("/api/items/{$item->id}");
            $showResponse->assertStatus(200);
            expect(json_decode($showResponse->getContent()))->not->toBeNull();
            
            // STORE
            $storeData = [
                'name' => 'JSON Test Item',
                'description' => 'Testing JSON response',
                'price' => 15.00,
                'stock' => 10
            ];
            $storeResponse = $this->postJson('/api/items', $storeData);
            $storeResponse->assertStatus(200);
            expect(json_decode($storeResponse->getContent()))->not->toBeNull();
            
            // UPDATE
            $updateData = [
                'name' => 'Updated JSON Test Item',
                'description' => 'Updated JSON testing',
                'price' => 25.00,
                'stock' => 20
            ];
            $updateResponse = $this->putJson("/api/items/{$item->id}", $updateData);
            $updateResponse->assertStatus(200);
            expect(json_decode($updateResponse->getContent()))->not->toBeNull();
            
            // DELETE
            $deleteResponse = $this->deleteJson("/api/items/{$item->id}");
            $deleteResponse->assertStatus(200);
            $deleteData = json_decode($deleteResponse->getContent(), true);
            expect($deleteData['success'])->toBe(true);
        });
    });
});