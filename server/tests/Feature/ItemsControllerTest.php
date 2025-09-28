<?php

use App\Models\Item;
use Illuminate\Foundation\Testing\RefreshDatabase;

uses(RefreshDatabase::class);

describe('ItemsController', function () {
    
    describe('index method', function () {
        it('returns paginated list of items ordered by created_at desc', function () {
            // Arrange: Create test items with slight delay to ensure ordering
            $firstItem = Item::factory()->create();
            sleep(1); // Ensure different timestamps
            $secondItem = Item::factory()->create();
            sleep(1);
            $thirdItem = Item::factory()->create();
            
            // Act: Make GET request to items endpoint
            $response = $this->getJson('/api/items');
            
            // Assert: Check response structure and data
            $response->assertStatus(200);
            
            $responseData = json_decode($response->getContent(), true);
            
            expect($responseData)->toHaveKey('data');
            expect($responseData)->toHaveKey('current_page');
            expect($responseData)->toHaveKey('per_page');
            expect($responseData['data'])->toHaveCount(3);
            
            // Verify items are ordered by created_at desc (newest first)
            $responseItems = $responseData['data'];
            expect($responseItems[0]['id'])->toBe($thirdItem->id);
            expect($responseItems[1]['id'])->toBe($secondItem->id);
            expect($responseItems[2]['id'])->toBe($firstItem->id);
        });

        it('returns empty paginated response when no items exist', function () {
            // Act: Make GET request when no items exist
            $response = $this->getJson('/api/items');
            
            // Assert: Check empty response structure
            $response->assertStatus(200);
            
            $responseData = json_decode($response->getContent(), true);
            expect($responseData['data'])->toHaveCount(0);
        });

        it('paginates items correctly', function () {
            // Arrange: Create more items than default pagination
            Item::factory()->count(20)->create();
            
            // Act: Make GET request
            $response = $this->getJson('/api/items');
            
            // Assert: Check pagination works
            $response->assertStatus(200);
            
            $responseData = json_decode($response->getContent(), true);
            expect($responseData)->toHaveKey('total');
            expect($responseData['total'])->toBe(20);
            expect($responseData['data'])->toHaveCount(15); // Laravel default per_page
        });
    });

    describe('show method', function () {
        it('returns specific item when valid id provided', function () {
            // Arrange: Create a test item
            $item = Item::factory()->create([
                'name' => 'Test Item',
                'description' => 'Test Description',
                'price' => 25.99,
                'stock' => 10
            ]);
            
            // Act: Make GET request to specific item
            $response = $this->getJson("/api/items/{$item->id}");
            
            // Assert: Check response contains correct item data
            $response->assertStatus(200);
            
            $responseData = json_decode($response->getContent(), true);
            expect($responseData['id'])->toBe($item->id);
            expect($responseData['name'])->toBe('Test Item');
            expect($responseData['description'])->toBe('Test Description');
            expect($responseData['price'])->toBe(25.99);
            expect($responseData['stock'])->toBe(10);
        });

        it('returns 404 when item does not exist', function () {
            // Act: Make GET request to non-existent item
            $response = $this->getJson('/api/items/999');
            
            // Assert: Check 404 response
            $response->assertStatus(404);
        });
    });

    describe('store method', function () {
        it('creates new item with valid data', function () {
            // Arrange: Prepare valid item data
            $itemData = [
                'name' => 'New Test Item',
                'description' => 'This is a test description',
                'price' => 15.50,
                'stock' => 20
            ];
            
            // Act: Make POST request to create item
            $response = $this->postJson('/api/items', $itemData);
            
            // Assert: Check successful creation
            $response->assertStatus(200);
            
            $responseData = json_decode($response->getContent(), true);
            expect($responseData['name'])->toBe('New Test Item');
            expect($responseData['description'])->toBe('This is a test description');
            expect($responseData['price'])->toBe(15.50);
            expect($responseData['stock'])->toBe(20);
            
            // Verify item was saved to database
            $this->assertDatabaseHas('items', $itemData);
        });

        it('validates required fields', function () {
            // Act: Make POST request with empty data
            $response = $this->postJson('/api/items', []);
            
            // Assert: Check validation errors
            $response->assertStatus(422);
            $response->assertJsonValidationErrors(['name', 'description', 'price', 'stock']);
        });

        it('validates name field requirements', function () {
            $baseData = [
                'description' => 'Valid description',
                'price' => 10.00,
                'stock' => 5
            ];

            // Test missing name
            $response = $this->postJson('/api/items', $baseData);
            $response->assertStatus(422);
            $response->assertJsonValidationErrors(['name']);

            // Test name too short (less than 4 characters)
            $response = $this->postJson('/api/items', array_merge($baseData, ['name' => 'abc']));
            $response->assertStatus(422);
            $response->assertJsonValidationErrors(['name']);

            // Test name too long (more than 255 characters)
            $longName = str_repeat('a', 256);
            $response = $this->postJson('/api/items', array_merge($baseData, ['name' => $longName]));
            $response->assertStatus(422);
            $response->assertJsonValidationErrors(['name']);
        });

        it('validates description field requirements', function () {
            $baseData = [
                'name' => 'Valid Name',
                'price' => 10.00,
                'stock' => 5
            ];

            // Test missing description
            $response = $this->postJson('/api/items', $baseData);
            $response->assertStatus(422);
            $response->assertJsonValidationErrors(['description']);

            // Test description too short (less than 5 characters)
            $response = $this->postJson('/api/items', array_merge($baseData, ['description' => 'abcd']));
            $response->assertStatus(422);
            $response->assertJsonValidationErrors(['description']);
        });

        it('validates price field requirements', function () {
            $baseData = [
                'name' => 'Valid Name',
                'description' => 'Valid description',
                'stock' => 5
            ];

            // Test missing price
            $response = $this->postJson('/api/items', $baseData);
            $response->assertStatus(422);
            $response->assertJsonValidationErrors(['price']);

            // Test negative price
            $response = $this->postJson('/api/items', array_merge($baseData, ['price' => -5.00]));
            $response->assertStatus(422);
            $response->assertJsonValidationErrors(['price']);

            // Test non-numeric price
            $response = $this->postJson('/api/items', array_merge($baseData, ['price' => 'not-a-number']));
            $response->assertStatus(422);
            $response->assertJsonValidationErrors(['price']);
        });

        it('validates stock field requirements', function () {
            $baseData = [
                'name' => 'Valid Name',
                'description' => 'Valid description',
                'price' => 10.00
            ];

            // Test missing stock
            $response = $this->postJson('/api/items', $baseData);
            $response->assertStatus(422);
            $response->assertJsonValidationErrors(['stock']);

            // Test negative stock
            $response = $this->postJson('/api/items', array_merge($baseData, ['stock' => -1]));
            $response->assertStatus(422);
            $response->assertJsonValidationErrors(['stock']);

            // Test non-integer stock
            $response = $this->postJson('/api/items', array_merge($baseData, ['stock' => 'not-a-number']));
            $response->assertStatus(422);
            $response->assertJsonValidationErrors(['stock']);
        });
    });

    describe('update method', function () {
        it('updates existing item with valid data', function () {
            // Arrange: Create existing item
            $item = Item::factory()->create([
                'name' => 'Original Name',
                'description' => 'Original Description',
                'price' => 10.00,
                'stock' => 5
            ]);

            $updateData = [
                'name' => 'Updated Name',
                'description' => 'Updated Description',
                'price' => 25.99,
                'stock' => 15
            ];
            
            // Act: Make PUT request to update item
            $response = $this->putJson("/api/items/{$item->id}", $updateData);
            
            // Assert: Check successful update
            $response->assertStatus(200);
            
            $responseData = json_decode($response->getContent(), true);
            expect($responseData['name'])->toBe('Updated Name');
            expect($responseData['description'])->toBe('Updated Description');
            expect($responseData['price'])->toBe(25.99);
            expect($responseData['stock'])->toBe(15);
            
            // Verify item was updated in database
            $this->assertDatabaseHas('items', array_merge(['id' => $item->id], $updateData));
        });

        it('validates all fields when updating', function () {
            // Arrange: Create existing item
            $item = Item::factory()->create();
            
            // Act: Make PUT request with invalid data
            $response = $this->putJson("/api/items/{$item->id}", [
                'name' => 'ab', // too short
                'description' => 'abc', // too short
                'price' => -1, // negative
                'stock' => -1 // negative
            ]);
            
            // Assert: Check validation errors
            $response->assertStatus(422);
            $response->assertJsonValidationErrors(['name', 'description', 'price', 'stock']);
        });

        it('returns 404 when trying to update non-existent item', function () {
            // Arrange: Prepare valid update data
            $updateData = [
                'name' => 'Updated Name',
                'description' => 'Updated Description',
                'price' => 25.99,
                'stock' => 15
            ];
            
            // Act: Make PUT request to non-existent item
            $response = $this->putJson('/api/items/999', $updateData);
            
            // Assert: Check 404 response
            $response->assertStatus(404);
        });
    });

    describe('destroy method', function () {
        it('deletes existing item successfully', function () {
            // Arrange: Create item to delete
            $item = Item::factory()->create();
            
            // Act: Make DELETE request
            $response = $this->deleteJson("/api/items/{$item->id}");
            
            // Assert: Check successful deletion
            $response->assertStatus(200);
            
            $responseData = json_decode($response->getContent(), true);
            expect($responseData['success'])->toBe(true);
            
            // Verify item was deleted from database
            $this->assertDatabaseMissing('items', ['id' => $item->id]);
        });

        it('returns 404 when trying to delete non-existent item', function () {
            // Act: Make DELETE request to non-existent item
            $response = $this->deleteJson('/api/items/999');
            
            // Assert: Check 404 response
            $response->assertStatus(404);
        });

        it('actually removes item from database', function () {
            // Arrange: Create multiple items
            $items = Item::factory()->count(3)->create();
            $itemToDelete = $items->first();
            
            // Verify items exist before deletion
            expect(Item::count())->toBe(3);
            
            // Act: Delete one item
            $response = $this->deleteJson("/api/items/{$itemToDelete->id}");
            
            // Assert: Check only one item was deleted
            $response->assertStatus(200);
            expect(Item::count())->toBe(2);
            $this->assertDatabaseMissing('items', ['id' => $itemToDelete->id]);
        });
    });

    describe('integration tests', function () {
        it('can perform full CRUD operations', function () {
            // CREATE
            $createData = [
                'name' => 'Integration Test Item',
                'description' => 'Testing full CRUD operations',
                'price' => 99.99,
                'stock' => 50
            ];
            
            $createResponse = $this->postJson('/api/items', $createData);
            $createResponse->assertStatus(200);
            $createdItem = json_decode($createResponse->getContent(), true);
            
            // READ (show)
            $showResponse = $this->getJson("/api/items/{$createdItem['id']}");
            $showResponse->assertStatus(200);
            
            // READ (index)
            $indexResponse = $this->getJson('/api/items');
            $indexResponse->assertStatus(200);
            $indexData = json_decode($indexResponse->getContent(), true);
            expect($indexData['data'])->toHaveCount(1);
            
            // UPDATE
            $updateData = [
                'name' => 'Updated Integration Test Item',
                'description' => 'Updated description for testing',
                'price' => 149.99,
                'stock' => 75
            ];
            
            $updateResponse = $this->putJson("/api/items/{$createdItem['id']}", $updateData);
            $updateResponse->assertStatus(200);
            
            // DELETE
            $deleteResponse = $this->deleteJson("/api/items/{$createdItem['id']}");
            $deleteResponse->assertStatus(200);
            
            // Verify deletion
            $this->assertDatabaseMissing('items', ['id' => $createdItem['id']]);
        });
    });
});