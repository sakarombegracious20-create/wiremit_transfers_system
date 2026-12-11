import { BrowserRouter, Routes, Route } from "react-router-dom";
import Sidebar from "../src/componets/Sidebar";
import Dashboard from "../src/pages/Dashboard";
import Transfer from "../src/pages/Transfer";


function App() {
  return (
    <BrowserRouter>
      <div className="flex min-h-screen bg-gray-100">
        <Sidebar />

        <main className="flex-1 p-8">
          <Routes>
            <Route path="/" element={<Dashboard />} />
            <Route path="/transfer" element={<Transfer />} />
          </Routes>
        </main>
      </div>
    </BrowserRouter>
  );
}

export default App;