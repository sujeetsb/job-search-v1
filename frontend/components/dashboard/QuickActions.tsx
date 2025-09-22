'use client'

import Link from 'next/link'
import {
    DocumentArrowUpIcon,
    CogIcon,
    BellIcon,
    BriefcaseIcon
} from '@heroicons/react/24/outline'

export default function QuickActions() {
    const actions = [
        {
            name: 'Upload Resume',
            description: 'Upload and parse your resume',
            href: '/dashboard/profile',
            icon: DocumentArrowUpIcon,
            color: 'bg-blue-500',
        },
        {
            name: 'Job Preferences',
            description: 'Set your job preferences',
            href: '/dashboard/settings',
            icon: CogIcon,
            color: 'bg-green-500',
        },
        {
            name: 'Notifications',
            description: 'Manage your notifications',
            href: '/dashboard/notifications',
            icon: BellIcon,
            color: 'bg-yellow-500',
        },
        {
            name: 'Browse Jobs',
            description: 'Search and browse jobs',
            href: '/dashboard/jobs',
            icon: BriefcaseIcon,
            color: 'bg-purple-500',
        },
    ]

    return (
        <div className="card">
            <h3 className="text-lg font-medium text-gray-900 mb-4">Quick Actions</h3>
            <div className="space-y-3">
                {actions.map((action) => (
                    <Link
                        key={action.name}
                        href={action.href}
                        className="flex items-center p-3 rounded-lg border border-gray-200 hover:bg-gray-50 transition-colors"
                    >
                        <div className={`flex-shrink-0 p-2 rounded-md ${action.color}`}>
                            <action.icon className="h-5 w-5 text-white" />
                        </div>
                        <div className="ml-3">
                            <p className="text-sm font-medium text-gray-900">{action.name}</p>
                            <p className="text-xs text-gray-500">{action.description}</p>
                        </div>
                    </Link>
                ))}
            </div>
        </div>
    )
}
