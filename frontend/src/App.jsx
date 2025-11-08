import { useState } from 'react'
import AddItemForm from './components/AddItemForm'
import ItemsList from './components/ItemsList'
import WeeklyFeed from './components/WeeklyFeed'

function App() {
  const [refreshKey, setRefreshKey] = useState(0)

  // Callback to refresh the items list after adding a new item
  const handleItemAdded = () => {
    setRefreshKey(prevKey => prevKey + 1)
  }

  return (
    <div className="min-h-screen bg-gray-50">
      {/* Navbar */}
      <nav className="bg-gradient-to-r from-purple-600 to-indigo-600 shadow-lg">
        <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
          <div className="flex justify-between items-center h-16">
            <div className="flex items-center">
              <h1 className="text-white text-2xl font-bold">Synapse</h1>
              <p className="text-purple-200 ml-4 hidden sm:block">Your Knowledge Hub</p>
            </div>
          </div>
        </div>
      </nav>

      {/* Main Content */}
      <main className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 py-8">
        {/* Add Item Form */}
        <div className="mb-8">
          <AddItemForm onItemAdded={handleItemAdded} />
        </div>

        {/* Weekly Knowledge Feed */}
        <div className="mb-12">
          <WeeklyFeed key={refreshKey} />
        </div>

        {/* All Items List */}
        <div>
          <ItemsList key={refreshKey} />
        </div>
      </main>

      {/* Footer */}
      <footer className="bg-white border-t border-gray-200 mt-12">
        <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 py-4">
          <p className="text-center text-gray-500 text-sm">
            Synapse - Powered by FastAPI + React
          </p>
        </div>
      </footer>
    </div>
  )
}

export default App
