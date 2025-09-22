'use client'

import { useState, useEffect } from 'react'
import { UsersIcon, BriefcaseIcon, DocumentTextIcon, ChartBarIcon } from '@heroicons/react/24/outline'

interface StatsData {
    totalUsers: number
    totalJobs: number
    totalApplications: number
    activeJobs: number
}

export default function AdminStats() {
    const [stats, setStats] = useState<StatsData>({
        totalUsers: 0,
        totalJobs: 0,
        totalApplications: 0,
        activeJobs: 0
    })
    const [loading, setLoading] = useState(true)

    useEffect(() => {
        fetchStats()
    }, [])

    const fetchStats = async () => {
        try {
            // Mock data for now - will be replaced with actual API calls
            setTimeout(() => {
                setStats({
                    totalUsers: 1247,
                    totalJobs: 892,
                    totalApplications: 3456,
                    activeJobs: 156
                })
                setLoading(false)
            }, 1000)
        } catch (error) {
            console.error('Error fetching stats:', error)
            setLoading(false)
        }
    }

    const statCards = [
        {
            name: 'Total Users',
            value: stats.totalUsers,
            icon: UsersIcon,
            change: '+12%',
            changeType: 'increase'
        },
        {
            name: 'Total Jobs',
            value: stats.totalJobs,
            icon: BriefcaseIcon,
            change: '+8%',
            changeType: 'increase'
        },
        {
            name: 'Applications',
            value: stats.totalApplications,
            icon: DocumentTextIcon,
            change: '+23%',
            changeType: 'increase'
        },
        {
            name: 'Active Jobs',
            value: stats.activeJobs,
            icon: ChartBarIcon,
            change: '-2%',
            changeType: 'decrease'
        }
    ]

    if (loading) {
        return (
            <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-4 gap-6">
                {[...Array(4)].map((_, i) => (
                    <div key={i} className="bg-white p-6 rounded-lg shadow animate-pulse">
                        <div className="w-12 h-12 bg-gray-200 rounded-lg mb-4"></div>
                        <div className="h-4 bg-gray-200 rounded w-24 mb-2"></div>
                        <div className="h-8 bg-gray-200 rounded w-16"></div>
                    </div>
                ))}
            </div>
        )
    }

    return (
        <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-4 gap-6">
            {statCards.map((card) => (
                <div key={card.name} className="bg-white overflow-hidden shadow rounded-lg">
                    <div className="p-5">
                        <div className="flex items-center">
                            <div className="flex-shrink-0">
                                <card.icon className="h-6 w-6 text-gray-400" aria-hidden="true" />
                            </div>
                            <div className="ml-5 w-0 flex-1">
                                <dl>
                                    <dt className="text-sm font-medium text-gray-500 truncate">
                                        {card.name}
                                    </dt>
                                    <dd className="flex items-baseline">
                                        <div className="text-2xl font-semibold text-gray-900">
                                            {card.value.toLocaleString()}
                                        </div>
                                        {card.change && (
                                            <div className={`ml-2 flex items-baseline text-sm font-semibold ${
                                                card.changeType === 'increase' ? 'text-green-600' : 'text-red-600'
                                            }`}>
                                                {card.change}
                                            </div>
                                        )}
                                    </dd>
                                </dl>
                            </div>
                        </div>
                    </div>
                </div>
            ))}
        </div>
    )
}