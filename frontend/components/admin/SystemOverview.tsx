'use client'

import { CogIcon, ServerIcon, ClockIcon } from '@heroicons/react/24/outline'

export default function SystemOverview() {
    const systemStats = [
        {
            name: 'Server Status',
            value: 'Online',
            icon: ServerIcon,
            status: 'success'
        },
        {
            name: 'Uptime',
            value: '99.9%',
            icon: ClockIcon,
            status: 'success'
        },
        {
            name: 'API Status',
            value: 'Healthy',
            icon: CogIcon,
            status: 'success'
        }
    ]

    return (
        <div className="bg-white rounded-lg shadow">
            <div className="px-6 py-4 border-b border-gray-200">
                <h3 className="text-lg font-medium text-gray-900">System Overview</h3>
            </div>
            <div className="px-6 py-4">
                <div className="space-y-4">
                    {systemStats.map((stat) => (
                        <div key={stat.name} className="flex items-center justify-between">
                            <div className="flex items-center space-x-3">
                                <stat.icon className="h-5 w-5 text-gray-400" />
                                <span className="text-sm font-medium text-gray-900">
                                    {stat.name}
                                </span>
                            </div>
                            <span className={`inline-flex items-center px-2.5 py-0.5 rounded-full text-xs font-medium ${
                                stat.status === 'success'
                                    ? 'bg-green-100 text-green-800'
                                    : stat.status === 'warning'
                                    ? 'bg-yellow-100 text-yellow-800'
                                    : 'bg-red-100 text-red-800'
                            }`}>
                                {stat.value}
                            </span>
                        </div>
                    ))}
                </div>
            </div>
        </div>
    )
}