import { BrowserRouter as Router, Routes, Route } from 'react-router-dom';
import { Sidebar } from './components/Sidebar';
import { Dashboard } from './components/Dashboard';
import { Enrollment } from './components/Enrollment';
import { Personnel } from './components/Personnel';
import { SettingsPage } from './components/Settings';

function getBasename() {
  const base = import.meta.env.BASE_URL;
  if (base === '/') return undefined;
  return base.replace(/\/$/, '');
}

function App() {
  return (
    <Router basename={getBasename()}>
      <div className="flex h-screen bg-background text-gray-100 overflow-hidden">
        <Sidebar />
        <main className="flex-1 overflow-y-auto p-8 relative">
          <div className="absolute top-0 left-0 right-0 h-96 bg-gradient-to-b from-primary/10 to-transparent pointer-events-none" />
          <div className="relative z-10 max-w-7xl mx-auto">
            <Routes>
              <Route path="/" element={<Dashboard />} />
              <Route path="/personnel" element={<Personnel />} />
              <Route path="/enrollment" element={<Enrollment />} />
              <Route path="/settings" element={<SettingsPage />} />
            </Routes>
          </div>
        </main>
      </div>
    </Router>
  );
}

export default App;
