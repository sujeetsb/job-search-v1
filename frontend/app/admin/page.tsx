import { getServerSession } from 'next-auth'
import { authOptions } from '../api/auth/[...nextauth]/authOptions'
import { redirect } from 'next/navigation'
import AdminLayout from '../../components/layout/AdminLayout'
import AdminStats from '../../components/admin/AdminStats'
import RecentUsers from '../../components/admin/RecentUsers'
import RecentJobs from '../../components/admin/RecentJobs'
import SystemOverview from '../../components/admin/SystemOverview'

export default async function AdminDashboardPage() {
    const session = await getServerSession(authOptions)

    if (!session) {
        redirect('/auth/signin')
    }

    if (session.user?.role !== 'admin') {
        redirect('/dashboard')
    }

    return (
        <AdminLayout>
            <div className="space-y-6">
                <div>
                    <h1 className="text-2xl font-bold text-gray-900">
                        Admin Dashboard
                    </h1>
                    <p className="text-gray-600">
                        Manage users, jobs, and system settings.
                    </p>
                </div>

                <AdminStats />

                <div className="grid lg:grid-cols-3 gap-6">
                    <div className="lg:col-span-2">
                        <RecentUsers />
                    </div>
                    <div>
                        <SystemOverview />
                    </div>
                </div>

                <RecentJobs />
            </div>
        </AdminLayout>
    )
}