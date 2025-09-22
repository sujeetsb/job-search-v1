'use client'

import { useQuery } from 'react-query'
import {
    BriefcaseIcon,
    DocumentTextIcon,
    BellIcon,
    ChartBarIcon
} from '@heroicons/react/24/outline'
import apiClient from '../../lib/api'

export default function StatsCards() {
    const { data: applications } = useQuery('applications', async () => {
        const response = await apiClient.get('/applications/')
        return response.data
    })

    const { data: notifications } = useQuery('notifications', async () => {
        const response = await apiClient.get('/notifications/')
        return response.data
    })

    const stats = [
        {
            name: 'Total Applications',
            value: applications?.length || 0,
            icon: DocumentTextIcon,
            color: 'bg-blue-500',
        },
        {
            name: 'Pending Applications',
            value: applications?.filter((app: any) => app.status === 'applied').length || 0,
            icon: BriefcaseIcon,
            color: 'bg-yellow-500',
        },
        {
            name: 'Unread Notifications',
            value: notifications?.filter((notif: any) => !notif.is_read).length || 0,
            icon: BellIcon,
            color: 'bg-green-500',
        },
        {
            name: 'Match Rate',
            value: '85%',
            icon: ChartBarIcon,
            color: 'bg-purple-500',
        },
    ]

    return (
        <div className="grid grid-cols-1 gap-5 sm:grid-cols-2 lg:grid-cols-4">
            {stats.map((stat) => (
                <div key={stat.name} className="card">
                    <div className="flex items-center">
                        <div className={`flex-shrink-0 p-3 rounded-md ${stat.color}`}>
                            <stat.icon className="h-6 w-6 text-white" />
                        </div>
                        <div className="ml-5 w-0 flex-1">
                            <dl>
                                <dt className="text-sm font-medium text-gray-500 truncate">
                                    {stat.name}
                                </dt>
                                <dd className="text-lg font-medium text-gray-900">
                                    {stat.value}
                                </dd>
                            </dl>
                        </div>
                    </div>
                </div>
            ))}
        </div>
    )
}
