import { Outlet, Link, useLocation } from "react-router-dom";
import Header from "../components/Header";
import { navigation } from "../routes/navigation.js";
import "../styles/layout.css";

export default function MainLayout() {
    const { pathname } = useLocation();

    const isHome = pathname === "/dashboard";

    const currentPage = navigation.find(
        (item) =>
            pathname === item.path ||
            pathname.startsWith(item.path + "/")
    );

    const title = isHome
        ? "Lecture Hall Booking"
        : currentPage?.label || "My Profile";

    return (
        <div className="app-shell">
            <Header />

            <section className="page-hero">
                <div className="container">
                    <div className="hero-eyebrow">
                        ACADEMIC RESOURCE MANAGEMENT
                    </div>

                    <h1>{title}</h1>

                    <p>
                        {isHome
                            ? "Find available spaces, reserve lecture halls and manage academic schedules without conflicts."
                            : `Lecture Hall Booking System / ${title}`}
                    </p>

                    {isHome && (
                        <div className="hero-actions">
                            <Link to="/book">+ Book a hall</Link>
                            <Link to="/calendar">View calendar →</Link>
                        </div>
                    )}
                </div>
            </section>

            <main className="container page-content">
                <Outlet />
            </main>

            <footer className="portal-footer">
                <div className="container">
                    Lecture Hall Booking System
                </div>
            </footer>
        </div>
    );
}