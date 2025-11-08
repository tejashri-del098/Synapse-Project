# Synapse Frontend

A modern React application for managing your knowledge items - articles, ideas, products, tutorials, and guides.

## Features

- Add new items with title, content, category, and type
- View all items in a beautiful card-based layout
- Weekly feed showing items from the last 7 days
- Visual statistics and summaries
- Delete items with confirmation
- Responsive design with Tailwind CSS
- Real-time loading states and error handling

## Tech Stack

- **React 18** - UI library
- **Vite** - Build tool and dev server
- **Tailwind CSS** - Utility-first CSS framework
- **Axios** - HTTP client for API calls

## Prerequisites

- Node.js (v16 or higher)
- npm or yarn
- Backend API running on `http://localhost:8000`

## Installation

1. Navigate to the frontend directory:
```bash
cd frontend
```

2. Install dependencies:
```bash
npm install
```

## Running the Application

1. Make sure the backend server is running on `http://localhost:8000`

2. Start the development server:
```bash
npm run dev
```

3. Open your browser and navigate to:
```
http://localhost:5173
```

## Available Scripts

- `npm run dev` - Start development server
- `npm run build` - Build for production
- `npm run preview` - Preview production build

## Project Structure

```
frontend/
├── public/              # Static files
├── src/
│   ├── components/      # React components
│   │   ├── AddItemForm.jsx    # Form to add new items
│   │   ├── ItemCard.jsx       # Individual item card
│   │   ├── ItemsList.jsx      # List all items
│   │   └── WeeklyFeed.jsx     # Recent items feed
│   ├── App.jsx          # Main app component
│   ├── main.jsx         # Entry point
│   └── index.css        # Global styles with Tailwind
├── index.html           # HTML template
├── package.json         # Dependencies
├── vite.config.js       # Vite configuration
├── tailwind.config.js   # Tailwind configuration
└── postcss.config.js    # PostCSS configuration
```

## API Integration

The frontend communicates with the backend API at `http://localhost:8000` using the following endpoints:

- `POST /add_item` - Create a new item
- `GET /get_items` - Get all items
- `GET /get_items/recent` - Get items from last 7 days
- `DELETE /delete_item/{id}` - Delete an item

## Features Overview

### Add Item Form
- Input fields for title, content, category, and type
- Type selection: Article, Idea, Product, Tutorial, Guide
- Form validation and error handling
- Success notifications

### Items List
- Grid layout with responsive columns
- Item cards with emoji icons based on type
- Color-coded type badges
- Delete functionality with confirmation
- Empty state when no items exist

### Weekly Feed
- Statistics summary with item counts by type
- Recent titles list (up to 5 items)
- Visual breakdown of items by type
- Filtered view of items from last 7 days

## Customization

### Change API URL
Edit the `API_URL` constant in the component files:
- `src/components/AddItemForm.jsx`
- `src/components/ItemsList.jsx`
- `src/components/WeeklyFeed.jsx`
- `src/components/ItemCard.jsx`

### Add New Item Types
1. Add the new type to the select dropdown in `AddItemForm.jsx`
2. Add emoji mapping in `ItemCard.jsx` `getTypeEmoji()` function
3. Add color mapping in `ItemCard.jsx` `getTypeColor()` function

## Troubleshooting

**Issue**: Cannot connect to API
- Solution: Make sure the backend is running on `http://localhost:8000`
- Check CORS is enabled on the backend

**Issue**: Blank page after running `npm run dev`
- Solution: Check the browser console for errors
- Ensure all dependencies are installed with `npm install`

**Issue**: Styles not loading
- Solution: Make sure Tailwind CSS is properly configured
- Run `npm install` to ensure all dependencies are installed

## License

MIT
