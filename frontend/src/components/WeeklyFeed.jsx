import { useState, useEffect } from 'react'
import axios from 'axios'
import ItemCard from './ItemCard'
import ItemDetailModal from './ItemDetailModal'

const API_URL = 'http://localhost:8000'

function WeeklyFeed() {
  const [items, setItems] = useState([])
  const [loading, setLoading] = useState(true)
  const [error, setError] = useState(null)
  const [stats, setStats] = useState({})
  const [selectedItem, setSelectedItem] = useState(null)
  const [isModalOpen, setIsModalOpen] = useState(false)

  // Fetch weekly summary from the API
  const fetchWeeklySummary = async () => {
    setLoading(true)
    setError(null)

    try {
      const response = await axios.get(`${API_URL}/weekly_summary`)
      const summary = response.data

      // Set the example items
      setItems(summary.examples || [])

      // Set the statistics by type
      setStats(summary.by_type || {})
    } catch (err) {
      console.error('Error fetching weekly summary:', err)
      setError('Failed to load weekly summary. Make sure the backend is running.')
    } finally {
      setLoading(false)
    }
  }

  // Fetch weekly summary on component mount
  useEffect(() => {
    fetchWeeklySummary()
  }, [])

  // Handle item deletion
  const handleDelete = (itemId) => {
    const deletedItem = items.find(item => item.id === itemId)
    const updatedItems = items.filter(item => item.id !== itemId)
    setItems(updatedItems)

    // Update stats
    if (deletedItem) {
      setStats(prevStats => ({
        ...prevStats,
        [deletedItem.type]: (prevStats[deletedItem.type] || 1) - 1
      }))
    }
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

  // Helper function to get emoji for type
  const getTypeEmoji = (type) => {
    const emojiMap = {
      'Article': '📄',
      'Idea': '💡',
      'Product': '📦',
      'Tutorial': '🎓',
      'Guide': '📚'
    }
    return emojiMap[type] || '📌'
  }

  if (loading) {
    return (
      <div className="flex justify-center items-center py-12">
        <div className="animate-spin rounded-full h-12 w-12 border-b-2 border-purple-600"></div>
        <span className="ml-3 text-gray-600">Loading weekly feed...</span>
      </div>
    )
  }

  if (error) {
    return (
      <div className="bg-red-50 border border-red-200 text-red-700 px-6 py-4 rounded-lg">
        <p className="font-semibold">Error</p>
        <p>{error}</p>
        <button
          onClick={fetchWeeklySummary}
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
        <div className="text-6xl mb-4">📅</div>
        <h3 className="text-xl font-semibold text-gray-700 mb-2">No recent items</h3>
        <p className="text-gray-500">No items were added in the last 7 days.</p>
      </div>
    )
  }

  return (
    <div>
      {/* Header with title and refresh button */}
      <div className="flex items-center justify-between mb-6">
        <div>
          <h2 className="text-2xl font-bold text-gray-800">Your Weekly Knowledge Feed</h2>
          <p className="text-gray-500 text-sm mt-1">Items from the last 7 days</p>
        </div>
        <button
          onClick={fetchWeeklySummary}
          className="px-4 py-2 text-purple-600 hover:text-purple-700 font-medium transition-colors flex items-center"
        >
          <svg className="w-5 h-5 mr-2" fill="none" stroke="currentColor" viewBox="0 0 24 24">
            <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M4 4v5h.582m15.356 2A8.001 8.001 0 004.582 9m0 0H9m11 11v-5h-.581m0 0a8.003 8.003 0 01-15.357-2m15.357 2H15" />
          </svg>
          Refresh
        </button>
      </div>

      {/* Statistics Summary */}
      <div className="bg-gradient-to-r from-purple-50 to-indigo-50 rounded-lg p-6 mb-8 border border-purple-100">
        <h3 className="text-lg font-semibold text-gray-800 mb-4">Weekly Summary</h3>

        <div className="grid grid-cols-2 md:grid-cols-3 lg:grid-cols-5 gap-4">
          {/* Total Count */}
          <div className="bg-white rounded-lg p-4 shadow-sm">
            <div className="text-2xl mb-1">📊</div>
            <div className="text-2xl font-bold text-purple-600">{items.length}</div>
            <div className="text-xs text-gray-600">Total Items</div>
          </div>

          {/* Breakdown by type */}
          {Object.entries(stats).map(([type, count]) => (
            count > 0 && (
              <div key={type} className="bg-white rounded-lg p-4 shadow-sm">
                <div className="text-2xl mb-1">{getTypeEmoji(type)}</div>
                <div className="text-2xl font-bold text-gray-800">{count}</div>
                <div className="text-xs text-gray-600">{type}</div>
              </div>
            )
          ))}
        </div>

        {/* Sample titles */}
        {items.length > 0 && (
          <div className="mt-6">
            <h4 className="text-sm font-semibold text-gray-700 mb-2">Recent Titles:</h4>
            <ul className="space-y-1">
              {items.slice(0, 5).map((item) => (
                <li key={item.id} className="text-sm text-gray-600 flex items-center">
                  <span className="mr-2">{getTypeEmoji(item.type)}</span>
                  <span className="truncate">{item.title}</span>
                </li>
              ))}
            </ul>
          </div>
        )}
      </div>

      {/* Sample Items Grid - showing up to 5 examples */}
      {items.length > 0 && (
        <div>
          <h3 className="text-lg font-semibold text-gray-800 mb-4">Sample Items</h3>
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
        </div>
      )}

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

export default WeeklyFeed
