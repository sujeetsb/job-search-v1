import { getServerSession } from 'next-auth'
import { authOptions } from '../api/auth/[...nextauth]/authOptions'
import { redirect } from 'next/navigation'
import DashboardLayout from '../../components/layout/DashboardLayout'
import QuickActions from '../../components/dashboard/QuickActions'
import RecentJobs from '../../components/dashboard/RecentJobs'
import StatsCards from '../../components/dashboard/StatsCards'

export default async function DashboardPage() {
    const session = await getServerSession(authOptions)

    if (!session) {
        redirect('/auth/signin')
    }

    return (
        <DashboardLayout>
            <div className="space-y-6">
                <div>
                    <h1 className="text-2xl font-bold text-gray-900">
                        Welcome back, {session.user?.name}!
                    </h1>
                    <p className="text-gray-600">
                        Here's what's happening with your job search.
                    </p>
                </div>

                <StatsCards />

                <div className="grid lg:grid-cols-3 gap-6">
                    <div className="lg:col-span-2">
                        <RecentJobs />
                    </div>
                    <div>
                        <QuickActions />
                    </div>
                </div>
            </div>
        </DashboardLayout>
    )
}
