<?php

namespace App\Http\Controllers;

use App\Models\Item;
use Illuminate\Http\Request;

class ItemsController
{
    // Display a listing of the items
    public function index() {
        $items = Item::orderBy('created_at', 'desc')->paginate();
        return json_encode($items);
    }

    // Display information about an item
    public function show(Item $item) {
        return json_encode($item);
    }

    // Create an item
    public function store(Request $request) {
        $data = $request->validate([
            'name' => 'required|string|min:4|max:255',
            'description' => 'required|string|min:5',
            'price' => 'required|numeric|min:0',
            'stock' => 'required|integer|min:0'
        ]);

        $item = Item::create($data);

        return json_encode($item);
    }

    // Update an item
    public function update(Request $request, Item $item) {
        $data = $request->validate([
            'name' => 'required|string|min:4|max:255',
            'description' => 'required|string|min:5',
            'price' => 'required|numeric|min:0',
            'stock' => 'required|integer|min:0'
        ]);

        $item->update($data);

        return json_encode($item);
    }

    // Delete an item
    public function destroy(Item $item) {
        $item->delete();

        return json_encode(['success' => true]);
    }
}
