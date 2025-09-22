'use client'

import { useState, useEffect } from 'react'
import { BriefcaseIcon } from '@heroicons/react/24/outline'

interface Job {
    id: string
    title: string
    company: string
    location: string
    type: string
    status: string
    createdAt: string
}

export default function RecentJobs() {
    const [jobs, setJobs] = useState<Job[]>([])
    const [loading, setLoading] = useState(true)

    useEffect(() => {
        fetchRecentJobs()
    }, [])

    const fetchRecentJobs = async () => {
        try {
            // Mock data for now - will be replaced with actual API calls
            setTimeout(() => {
                setJobs([
                    {
                        id: '1',
                        title: 'Senior Frontend Developer',
                        company: 'Tech Corp',
                        location: 'San Francisco, CA',
                        type: 'Full-time',
                        status: 'active',
                        createdAt: '2024-01-15'
                    },
                    {
                        id: '2',
                        title: 'Product Manager',
                        company: 'Innovation Labs',
                        location: 'New York, NY',
                        type: 'Full-time',
                        status: 'active',
                        createdAt: '2024-01-14'
                    },
                    {
                        id: '3',
                        title: 'UX Designer',
                        company: 'Design Studio',
                        location: 'Remote',
                        type: 'Contract',
                        status: 'inactive',
                        createdAt: '2024-01-13'
                    }
                ])
                setLoading(false)
            }, 1000)
        } catch (error) {
            console.error('Error fetching jobs:', error)
            setLoading(false)
        }
    }

    if (loading) {
        return (
            <div className="bg-white rounded-lg shadow p-6">
                <div className="animate-pulse">
                    <div className="h-6 bg-gray-200 rounded w-32 mb-4"></div>
                    {[...Array(3)].map((_, i) => (
                        <div key={i} className="flex items-center justify-between py-3 border-b border-gray-200">
                            <div>
                                <div className="h-4 bg-gray-200 rounded w-48 mb-1"></div>
                                <div className="h-3 bg-gray-200 rounded w-32"></div>
                            </div>
                            <div className="w-16 h-6 bg-gray-200 rounded"></div>
                        </div>
                    ))}
                </div>
            </div>
        )
    }

    return (
        <div className="bg-white rounded-lg shadow">
            <div className="px-6 py-4 border-b border-gray-200">
                <div className="flex items-center justify-between">
                    <h3 className="text-lg font-medium text-gray-900">Recent Jobs</h3>
                    <BriefcaseIcon className="h-5 w-5 text-gray-400" />
                </div>
            </div>
            <div className="px-6 py-4">
                <div className="space-y-4">
                    {jobs.map((job) => (
                        <div key={job.id} className="flex items-center justify-between">
                            <div>
                                <p className="text-sm font-medium text-gray-900">{job.title}</p>
                                <p className="text-sm text-gray-500">
                                    {job.company} • {job.location}
                                </p>
                            </div>
                            <div className="flex items-center space-x-2">
                                <span className={`inline-flex items-center px-2.5 py-0.5 rounded-full text-xs font-medium ${
                                    job.status === 'active'
                                        ? 'bg-green-100 text-green-800'
                                        : 'bg-red-100 text-red-800'
                                }`}>
                                    {job.status}
                                </span>
                                <span className="text-xs text-gray-500">
                                    {job.type}
                                </span>
                            </div>
                        </div>
                    ))}
                </div>
                <div className="mt-6">
                    <a
                        href="/admin/jobs"
                        className="text-sm text-primary-600 hover:text-primary-500 font-medium"
                    >
                        View all jobs →
                    </a>
                </div>
            </div>
        </div>
    )
}