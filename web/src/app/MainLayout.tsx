import { NavLink, Outlet } from "react-router-dom";

export default function MainLayout() {
  return (
    <div>
      <header className="bg-gray-800 p-4 text-white">
        <nav className="flex flex-col md:flex-row justify-around">
          <h1 className="text-xl font-bold mb-4 md:mb-0">App MAMM</h1>
          <ul className="flex flex-col md:flex-row space-y-4 md:space-y-0 md:space-x-4">
            <li>
              <NavLink
                to="/"
                className={({ isActive }) =>
                  isActive ? "text-yellow-300" : "text-white"
                }
              >
                Inicio
              </NavLink>

            </li>
            <li>
              <NavLink
                to="/listas"
                className={({ isActive }) =>
                  isActive ? "text-yellow-300" : "text-white"
                }
              >
                Listas
              </NavLink>

            </li>
            <li>
              <NavLink
                to="/calendario"
                className={({ isActive }) =>
                  isActive ? "text-yellow-300" : "text-white"
                }
              >
                Calendario
              </NavLink>

            </li>
          </ul>
        </nav>
      </header>

      <main>
        <Outlet></Outlet>
      </main>
    </div>
  )
}

