import { BrowserRouter, Routes, Route } from 'react-router';

function App() {
  return (
    <BrowserRouter>
      <div className="min-h-screen bg-white dark:bg-dark-900">
        <Routes>
          <Route path="/" element={<HomePage />} />
        </Routes>
      </div>
    </BrowserRouter>
  );
}

function HomePage() {
  return (
    <div className="max-w-[600px] mx-auto px-8 py-12">
      <h1 className="text-2xl font-bold text-gray-900 dark:text-gray-50">
        Welcome to {{project_name}}
      </h1>
    </div>
  );
}

export default App;
