import { NavLink } from "react-router-dom";
import { LayoutDashboard, Send } from "lucide-react";

export default function Sidebar() {
  const linkStyle = ({ isActive }) =>
    `flex items-center gap-3 px-4 py-3 rounded-lg transition ${
      isActive
        ? "bg-blue-600 text-white"
        : "text-gray-600 hover:bg-gray-100"
    }`;

  return (
    <aside className="w-64 min-h-screen bg-white border-r p-5">
      <h2 className="text-xl font-bold text-blue-600 mb-10">
        Wiremit
      </h2>

      <nav className="space-y-2">
        <NavLink to="/" end className={linkStyle}>
          <LayoutDashboard size={20} />
          Dashboard
        </NavLink>

        <NavLink to="/transfer" className={linkStyle}>
          <Send size={20} />
          Transfer
        </NavLink>
      </nav>
    </aside>
  );
}