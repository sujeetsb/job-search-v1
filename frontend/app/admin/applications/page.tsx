import { getServerSession } from 'next-auth'
import { authOptions } from '../../api/auth/[...nextauth]/authOptions'
import { redirect } from 'next/navigation'
import AdminLayout from '../../../components/layout/AdminLayout'
import ApplicationOverview from '../../../components/admin/ApplicationOverview'

export default async function AdminApplicationsPage() {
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
                        Application Overview
                    </h1>
                    <p className="text-gray-600">
                        Monitor all job applications across the platform.
                    </p>
                </div>

                <ApplicationOverview />
            </div>
        </AdminLayout>
    )
}