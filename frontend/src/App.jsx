import {
    BrowserRouter,
    Routes,
    Route,
    Navigate,
} from "react-router-dom";

// Shared layouts and routes
import ProtectedRoute from "./routes/ProtectedRoute";
import MainLayout from "./layouts/MainLayout";
import AdminLayout from "./layouts/AdminLayout";

// Accounts
import LoginPage from "./features/accounts/LoginPage";
import ProfilePage from "./features/accounts/ProfilePage";
import ManageUsersPage from "./features/accounts/ManageUsersPage";

// Resources
import LectureHallsPage from "./features/resources/LectureHallsPage";
import ManageLectureHallsPage from "./features/resources/ManageLectureHallsPage";
import DepartmentsPage from "./features/resources/DepartmentsPage";

// Bookings
import BookHallPage from "./features/bookings/BookHallPage";
import MyBookingsPage from "./features/bookings/MyBookingsPage";
import BookingRequestsPage from "./features/bookings/BookingRequestsPage";

// Scheduling
import CalendarPage from "./features/scheduling/CalendarPage";
import TimetablesPage from "./features/scheduling/TimetablesPage";
import MaintenancePage from "./features/scheduling/MaintenancePage";

// Notifications and dashboard
import NotificationsPage from "./features/notifications/NotificationsPage";
import DashboardPage from "./features/dashboard/DashboardPage";

export default function App() {
    return (
        <BrowserRouter>
            <Routes>
                <Route path="/login" element={<LoginPage />} />

                <Route element={<ProtectedRoute />}>
                    <Route element={<MainLayout />}>

                        <Route path="/dashboard" element={<DashboardPage />} />

                        <Route path="/lecture-halls" element={<LectureHallsPage />} />

                        <Route path="/book" element={<BookHallPage />} />

                        <Route path="/calendar" element={<CalendarPage />} />

                        <Route path="/my-bookings" element={<MyBookingsPage />} />

                        <Route path="/notifications" element={<NotificationsPage />} />

                        <Route path="/profile" element={<ProfilePage />} />

                        {/* Administrator routes */}
                        <Route
                            path="/administration"
                            element={<AdminLayout />}
                        >
                            <Route
                                index
                                element={<Navigate to="requests" replace />}
                            />

                            <Route path="requests" element={<BookingRequestsPage />} />

                            <Route path="halls" element={<ManageLectureHallsPage />} />

                            <Route path="departments" element={<DepartmentsPage />} />

                            <Route path="users" element={<ManageUsersPage />} />

                            <Route path="timetables" element={<TimetablesPage />} />

                            <Route path="maintenance" element={<MaintenancePage />} />
                        </Route>
                    </Route>
                </Route>

                <Route
                    path="/"
                    element={<Navigate to="/dashboard" replace />}
                />

                <Route
                    path="*"
                    element={<h1>404 - Page Not Found</h1>}
                />
            </Routes>
        </BrowserRouter>
    );
}