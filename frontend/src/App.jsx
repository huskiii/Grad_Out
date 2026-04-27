import { Route, BrowserRouter as Router, Routes } from 'react-router-dom';
import './App.css'
import Activities from './Pages/Activities/Activities';
import AlumnisPage from './Pages/Alumni/Alumni';
import Profile from './Pages/Profile/Profile';
import Dashboard from './Pages/Dashboard/Dashboard'
import Login from './Pages/Login/Login';
function App() {

  return (
    <Router>
      <Routes>
        <Route path="/" element={<Dashboard />} />
        <Route path="/login" element={<Login />} />
        <Route path="/profile" element={<Profile />} />
        <Route path="/activities" element={<Activities />} />
        <Route path="/alumni" element={<AlumnisPage />} />
      </Routes>
    </Router>
  )
}

export default App;
