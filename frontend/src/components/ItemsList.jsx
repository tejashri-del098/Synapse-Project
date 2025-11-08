import { useState, useEffect } from 'react'
import axios from 'axios'
import ItemCard from './ItemCard'
import ItemDetailModal from './ItemDetailModal'

const API_URL = 'http://localhost:8000'

function ItemsList() {
  const [items, setItems] = useState([])
  const [loading, setLoading] = useState(true)
  const [error, setError] = useState(null)
  const [selectedItem, setSelectedItem] = useState(null)
  const [isModalOpen, setIsModalOpen] = useState(false)

  // Fetch all items from the API
  const fetchItems = async () => {
    setLoading(true)
    setError(null)

    try {
      const response = await axios.get(`${API_URL}/get_items`)
      setItems(response.data)
    } catch (err) {
      console.error('Error fetching items:', err)
      setError('Failed to load items. Make sure the backend is running.')
    } finally {
      setLoading(false)
    }
  }

  // Fetch items on component mount
  useEffect(() => {
    fetchItems()
  }, [])

  // Handle item deletion
  const handleDelete = (itemId) => {
    setItems(items.filter(item => item.id !== itemId))
  }

  // Handle opening detail modal
  const handleItemClick = (item) => {
    setSelectedItem(item)
    setIsModalOpen(true)
  }

  // Handle closing modal
  const handleCloseModal = () => {
    setIsModalOpen(false)
    setSelectedItem(null)
  }

  if (loading) {
    return (
      <div className="flex justify-center items-center py-12">
        <div className="animate-spin rounded-full h-12 w-12 border-b-2 border-purple-600"></div>
        <span className="ml-3 text-gray-600">Loading items...</span>
      </div>
    )
  }

  if (error) {
    return (
      <div className="bg-red-50 border border-red-200 text-red-700 px-6 py-4 rounded-lg">
        <p className="font-semibold">Error</p>
        <p>{error}</p>
        <button
          onClick={fetchItems}
          className="mt-3 px-4 py-2 bg-red-600 text-white rounded-md hover:bg-red-700 transition-colors"
        >
          Retry
        </button>
      </div>
    )
  }

  if (items.length === 0) {
    return (
      <div className="text-center py-12">
        <div className="text-6xl mb-4">📭</div>
        <h3 className="text-xl font-semibold text-gray-700 mb-2">No items yet</h3>
        <p className="text-gray-500">Add your first item using the form above!</p>
      </div>
    )
  }

  return (
    <div>
      <div className="flex items-center justify-between mb-6">
        <h2 className="text-2xl font-bold text-gray-800">
          All Items ({items.length})
        </h2>
        <button
          onClick={fetchItems}
          className="px-4 py-2 text-purple-600 hover:text-purple-700 font-medium transition-colors flex items-center"
        >
          <svg className="w-5 h-5 mr-2" fill="none" stroke="currentColor" viewBox="0 0 24 24">
            <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M4 4v5h.582m15.356 2A8.001 8.001 0 004.582 9m0 0H9m11 11v-5h-.581m0 0a8.003 8.003 0 01-15.357-2m15.357 2H15" />
          </svg>
          Refresh
        </button>
      </div>

      <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-6">
        {items.map((item) => (
          <ItemCard
            key={item.id}
            item={item}
            onDelete={handleDelete}
            onClick={() => handleItemClick(item)}
          />
        ))}
      </div>

      {/* Detail Modal */}
      <ItemDetailModal
        item={selectedItem}
        isOpen={isModalOpen}
        onClose={handleCloseModal}
        onDelete={handleDelete}
      />
    </div>
  )
}

export default ItemsList
