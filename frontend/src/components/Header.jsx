import { NavLink, Link } from "react-router-dom";
import useAuth from "../context/useAuth";
import { navigation } from "../routes/navigation.js";

export default function Header() {
    const { user, logout } = useAuth();

    const name =
        `${user?.first_name || ""} ${user?.last_name || ""}`.trim()
        || user?.username;

    const roles = {
        admin: "Administrator",
        lecturer: "Lecturer",
        student: "Student Representative",
    };

    async function handleLogout() {
        try {
            await logout();
        } catch (error) {
            console.error(error);
        }
    }

    return (
        <header className="portal-header">
            <div className="container portal-top">
                <Link to="/dashboard" className="portal-brand">
                    <span className="portal-mark">
                        <svg
                            width="24"
                            height="24"
                            viewBox="0 0 24 24"
                            fill="none"
                            stroke="currentColor"
                            strokeWidth="1.7"
                        >
                            <rect x="3" y="5" width="18" height="16" rx="3" />
                            <path d="M7 3v4m10-4v4M3 10h18m-13 5 3 3 5-5" />
                        </svg>
                    </span>
                    <strong>Lecture Hall Booking System</strong>
                </Link>

                <div className="portal-account">
                    <span className="portal-avatar">
                        {name?.charAt(0).toUpperCase()}
                    </span>

                    <div className="portal-person">
                        <strong>{name}</strong>
                        <small>{roles[user?.role] || user?.role}</small>
                    </div>

                    <Link to="/profile" className="outline-button">
                        Profile
                    </Link>

                    <button
                        className="outline-button"
                        onClick={handleLogout}
                    >
                        Log out
                    </button>
                </div>
            </div>

            <nav className="container portal-nav">
                {navigation
                    .filter(
                        (item) =>
                            !item.adminOnly || user?.role === "admin"
                    )
                    .map((item) => (
                        <NavLink
                            key={item.path}
                            to={item.path}
                            className={({ isActive }) =>
                                isActive ? "nav-link active" : "nav-link"
                            }
                        >
                            {item.label}
                        </NavLink>
                    ))}
            </nav>
        </header>
    );
}