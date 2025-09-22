import { getServerSession } from 'next-auth'
import { authOptions } from '../../api/auth/[...nextauth]/authOptions'
import { redirect } from 'next/navigation'
import AdminLayout from '../../../components/layout/AdminLayout'
import JobManagement from '../../../components/admin/JobManagement'

export default async function AdminJobsPage() {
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
                        Job Management
                    </h1>
                    <p className="text-gray-600">
                        Manage all jobs in the system.
                    </p>
                </div>

                <JobManagement />
            </div>
        </AdminLayout>
    )
}