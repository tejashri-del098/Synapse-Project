import axios from 'axios'
import { useState } from 'react'

const API_URL = 'http://localhost:8000'

// Helper function to get emoji based on type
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
    'Article': 'bg-blue-100 text-blue-800 border-blue-200',
    'Idea': 'bg-yellow-100 text-yellow-800 border-yellow-200',
    'Product': 'bg-green-100 text-green-800 border-green-200',
    'Tutorial': 'bg-purple-100 text-purple-800 border-purple-200',
    'Guide': 'bg-pink-100 text-pink-800 border-pink-200'
  }
  return colorMap[type] || 'bg-gray-100 text-gray-800 border-gray-200'
}

function ItemDetailModal({ item, isOpen, onClose, onDelete }) {
  const [deleting, setDeleting] = useState(false)

  // Handle item deletion
  const handleDelete = async () => {
    if (!window.confirm('Are you sure you want to delete this item? This action cannot be undone.')) {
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

      // Close modal
      onClose()
    } catch (err) {
      console.error('Error deleting item:', err)
      alert('Failed to delete item')
      setDeleting(false)
    }
  }

  // Format date to readable format
  const formatDate = (dateString) => {
    const date = new Date(dateString)
    return date.toLocaleString('en-US', {
      year: 'numeric',
      month: 'long',
      day: 'numeric',
      hour: '2-digit',
      minute: '2-digit'
    })
  }

  // Don't render if modal is not open
  if (!isOpen || !item) return null

  return (
    <div className="fixed inset-0 bg-black bg-opacity-50 z-50 flex items-center justify-center p-4">
      {/* Modal Container */}
      <div className="bg-white rounded-2xl shadow-2xl max-w-4xl w-full max-h-[90vh] overflow-hidden flex flex-col">
        {/* Header */}
        <div className="bg-gradient-to-r from-purple-600 to-indigo-600 px-6 py-4 flex items-center justify-between">
          <div className="flex items-center space-x-3">
            <span className="text-5xl">{getTypeEmoji(item.type)}</span>
            <div>
              <h2 className="text-2xl font-bold text-white">{item.title}</h2>
              <p className="text-purple-100 text-sm">Created {formatDate(item.created_at)}</p>
            </div>
          </div>
          <button
            onClick={onClose}
            className="text-white hover:bg-white hover:bg-opacity-20 rounded-lg p-2 transition-all"
            title="Close"
          >
            <svg className="w-6 h-6" fill="none" stroke="currentColor" viewBox="0 0 24 24">
              <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M6 18L18 6M6 6l12 12" />
            </svg>
          </button>
        </div>

        {/* Content */}
        <div className="flex-1 overflow-y-auto p-6">
          {/* Badges */}
          <div className="flex flex-wrap gap-3 mb-6">
            <span className={`px-4 py-2 rounded-lg text-sm font-semibold border ${getTypeColor(item.type)}`}>
              {item.type}
            </span>
            <span className="inline-flex items-center bg-gray-100 text-gray-700 px-4 py-2 rounded-lg text-sm font-medium border border-gray-200">
              <svg className="w-4 h-4 mr-2" fill="currentColor" viewBox="0 0 20 20">
                <path fillRule="evenodd" d="M17.707 9.293a1 1 0 010 1.414l-7 7a1 1 0 01-1.414 0l-7-7A.997.997 0 012 10V5a3 3 0 013-3h5c.256 0 .512.098.707.293l7 7zM5 6a1 1 0 100-2 1 1 0 000 2z" clipRule="evenodd" />
              </svg>
              {item.category}
            </span>
            <span className="inline-flex items-center bg-indigo-50 text-indigo-700 px-4 py-2 rounded-lg text-sm font-mono border border-indigo-200">
              ID: {item.id.slice(0, 8)}
            </span>
          </div>

          {/* Image (if present) */}
          {item.image_url && (
            <div className="mb-6">
              <img
                src={`http://localhost:8000${item.image_url}`}
                alt={item.title}
                className="w-full max-h-96 object-contain rounded-lg border-2 border-gray-200"
              />
            </div>
          )}

          {/* Summary */}
          <div className="mb-6">
            <h3 className="text-sm font-semibold text-gray-500 uppercase tracking-wide mb-2">
              AI Summary
            </h3>
            <p className="text-lg text-gray-700 bg-blue-50 border border-blue-200 rounded-lg p-4">
              {item.summary}
            </p>
          </div>

          {/* Full Content */}
          <div className="mb-6">
            <h3 className="text-sm font-semibold text-gray-500 uppercase tracking-wide mb-2">
              Full Content
            </h3>
            <div className="prose max-w-none bg-gray-50 rounded-lg p-4 border border-gray-200">
              <p className="text-gray-800 whitespace-pre-wrap leading-relaxed">
                {item.content}
              </p>
            </div>
          </div>

          {/* Metadata */}
          <div className="bg-gray-50 rounded-lg p-4 border border-gray-200">
            <h3 className="text-sm font-semibold text-gray-500 uppercase tracking-wide mb-3">
              Metadata
            </h3>
            <div className="grid grid-cols-1 md:grid-cols-2 gap-4 text-sm">
              <div>
                <span className="text-gray-500">Created At:</span>
                <p className="text-gray-900 font-medium">{formatDate(item.created_at)}</p>
              </div>
              <div>
                <span className="text-gray-500">Item ID:</span>
                <p className="text-gray-900 font-mono text-xs">{item.id}</p>
              </div>
            </div>
          </div>
        </div>

        {/* Footer with Actions */}
        <div className="bg-gray-50 px-6 py-4 border-t border-gray-200 flex justify-between items-center">
          <button
            onClick={handleDelete}
            disabled={deleting}
            className="flex items-center space-x-2 px-5 py-2.5 bg-red-500 text-white rounded-lg hover:bg-red-600 transition-colors disabled:opacity-50 disabled:cursor-not-allowed font-medium"
          >
            <svg className="w-5 h-5" fill="none" stroke="currentColor" viewBox="0 0 24 24">
              <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M19 7l-.867 12.142A2 2 0 0116.138 21H7.862a2 2 0 01-1.995-1.858L5 7m5 4v6m4-6v6m1-10V4a1 1 0 00-1-1h-4a1 1 0 00-1 1v3M4 7h16" />
            </svg>
            <span>{deleting ? 'Deleting...' : 'Delete Item'}</span>
          </button>

          <button
            onClick={onClose}
            className="px-5 py-2.5 bg-gray-200 text-gray-700 rounded-lg hover:bg-gray-300 transition-colors font-medium"
          >
            Close
          </button>
        </div>
      </div>
    </div>
  )
}

export default ItemDetailModal
