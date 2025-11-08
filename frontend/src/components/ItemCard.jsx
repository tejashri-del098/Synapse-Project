import axios from 'axios'
import { useState } from 'react'

const API_URL = 'http://localhost:8000'

// Helper function to get emoji/icon based on type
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

// Helper function to get color based on type
const getTypeColor = (type) => {
  const colorMap = {
    'Article': 'bg-blue-100 text-blue-800',
    'Idea': 'bg-yellow-100 text-yellow-800',
    'Product': 'bg-green-100 text-green-800',
    'Tutorial': 'bg-purple-100 text-purple-800',
    'Guide': 'bg-pink-100 text-pink-800'
  }
  return colorMap[type] || 'bg-gray-100 text-gray-800'
}

function ItemCard({ item, onDelete, onClick }) {
  const [deleting, setDeleting] = useState(false)

  // Handle item deletion
  const handleDelete = async (e) => {
    // Stop event propagation to prevent opening modal
    e.stopPropagation()

    if (!window.confirm('Are you sure you want to delete this item?')) {
      return
    }

    setDeleting(true)
    try {
      await axios.delete(`${API_URL}/delete_item/${item.id}`)
      console.log('Item deleted successfully')

      // Trigger refresh in parent component
      if (onDelete) {
        onDelete(item.id)
      }
    } catch (err) {
      console.error('Error deleting item:', err)
      alert('Failed to delete item')
      setDeleting(false)
    }
  }

  // Format date to readable format
  const formatDate = (dateString) => {
    const date = new Date(dateString)
    return date.toLocaleDateString('en-US', {
      year: 'numeric',
      month: 'short',
      day: 'numeric'
    })
  }

  return (
    <div
      onClick={onClick}
      className="bg-white rounded-xl shadow-lg hover:shadow-2xl transition-all duration-300 p-6 border-2 border-gray-100 hover:border-indigo-200 hover:-translate-y-1 cursor-pointer"
    >
      {/* Header with emoji and type */}
      <div className="flex items-start justify-between mb-4">
        <div className="flex items-center space-x-3">
          <div className="text-4xl transform hover:scale-110 transition-transform">
            {getTypeEmoji(item.type)}
          </div>
          <span className={`px-3 py-1 rounded-full text-xs font-semibold shadow-sm ${getTypeColor(item.type)}`}>
            {item.type}
          </span>
        </div>
        <button
          onClick={handleDelete}
          disabled={deleting}
          className="text-red-500 hover:text-red-700 hover:bg-red-50 rounded-lg p-2 transition-all disabled:opacity-50"
          title="Delete item"
        >
          <svg className="w-5 h-5" fill="none" stroke="currentColor" viewBox="0 0 24 24">
            <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M19 7l-.867 12.142A2 2 0 0116.138 21H7.862a2 2 0 01-1.995-1.858L5 7m5 4v6m4-6v6m1-10V4a1 1 0 00-1-1h-4a1 1 0 00-1 1v3M4 7h16" />
          </svg>
        </button>
      </div>

      {/* Image (if present) */}
      {item.image_url && (
        <div className="mb-4">
          <img
            src={`http://localhost:8000${item.image_url}`}
            alt={item.title}
            className="w-full h-48 object-cover rounded-lg border border-gray-200"
          />
        </div>
      )}

      {/* Title */}
      <h3 className="text-xl font-bold text-gray-900 mb-3 leading-tight">
        {item.title}
      </h3>

      {/* Category */}
      <div className="mb-4">
        <span className="inline-flex items-center bg-gradient-to-r from-gray-50 to-gray-100 text-gray-700 px-3 py-1.5 rounded-lg text-sm font-medium border border-gray-200">
          <svg className="w-3 h-3 mr-1.5" fill="currentColor" viewBox="0 0 20 20">
            <path fillRule="evenodd" d="M17.707 9.293a1 1 0 010 1.414l-7 7a1 1 0 01-1.414 0l-7-7A.997.997 0 012 10V5a3 3 0 013-3h5c.256 0 .512.098.707.293l7 7zM5 6a1 1 0 100-2 1 1 0 000 2z" clipRule="evenodd" />
          </svg>
          {item.category}
        </span>
      </div>

      {/* Summary */}
      <p className="text-gray-600 text-sm mb-5 line-clamp-3 leading-relaxed">
        {item.summary}
      </p>

      {/* Footer with date */}
      <div className="flex items-center justify-between text-xs text-gray-500 pt-4 border-t border-gray-100">
        <span className="flex items-center">
          <svg className="w-3.5 h-3.5 mr-1.5" fill="none" stroke="currentColor" viewBox="0 0 24 24">
            <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M8 7V3m8 4V3m-9 8h10M5 21h14a2 2 0 002-2V7a2 2 0 00-2-2H5a2 2 0 00-2 2v12a2 2 0 002 2z" />
          </svg>
          {formatDate(item.created_at)}
        </span>
        <span className="flex items-center text-indigo-500 font-medium">
          View Details
          <svg className="w-4 h-4 ml-1" fill="none" stroke="currentColor" viewBox="0 0 24 24">
            <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M9 5l7 7-7 7" />
          </svg>
        </span>
      </div>
    </div>
  )
}

export default ItemCard
