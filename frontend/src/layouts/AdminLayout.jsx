import {
    NavLink,
    Outlet,
    Navigate,
} from "react-router-dom";

import useAuth from "../context/useAuth";

const adminNavigation = [
    { label: "Booking Requests", path: "requests" },
    { label: "Manage Lecture Halls", path: "halls" },
    { label: "Departments", path: "departments" },
    { label: "Manage Users", path: "users" },
    { label: "Timetables", path: "timetables" },
    { label: "Maintenance", path: "maintenance" },
];

export default function AdminLayout() {
    const { user } = useAuth();

    if (user?.role !== "admin") {
        return <Navigate to="/dashboard" replace />;
    }

    return (
        <div>
            <nav className="admin-subnav">
                {adminNavigation.map((item) => (
                    <NavLink
                        key={item.path}
                        to={`/administration/${item.path}`}
                        className={({ isActive }) =>
                            isActive ? "admin-link active" : "admin-link"
                        }
                    >
                        {item.label}
                    </NavLink>
                ))}
            </nav>

            <Outlet />
        </div>
    );
}