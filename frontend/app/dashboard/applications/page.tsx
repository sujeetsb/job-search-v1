'use client'

import { useState } from 'react'
import { useQuery } from 'react-query'
import { formatDistanceToNow } from 'date-fns'
import {
    DocumentTextIcon,
    EyeIcon,
    TrashIcon,
    CheckCircleIcon,
    XCircleIcon,
    ClockIcon
} from '@heroicons/react/24/outline'
import apiClient from '../../../lib/api'

interface Application {
    id: string
    status: string
    cover_letter: string
    auto_applied: boolean
    applied_at: string
    updated_at: string
    job_posting: {
        id: string
        title: string
        company: string
        location: string
        url: string
    }
}

const statusConfig = {
    applied: {
        label: 'Applied',
        color: 'bg-blue-100 text-blue-800',
        icon: ClockIcon
    },
    reviewed: {
        label: 'Under Review',
        color: 'bg-yellow-100 text-yellow-800',
        icon: EyeIcon
    },
    interviewed: {
        label: 'Interviewed',
        color: 'bg-purple-100 text-purple-800',
        icon: DocumentTextIcon
    },
    rejected: {
        label: 'Rejected',
        color: 'bg-red-100 text-red-800',
        icon: XCircleIcon
    },
    accepted: {
        label: 'Accepted',
        color: 'bg-green-100 text-green-800',
        icon: CheckCircleIcon
    }
}

export default function ApplicationsPage() {
    const [selectedStatus, setSelectedStatus] = useState<string>('all')

    const { data: applications, isLoading, refetch } = useQuery(
        'my-applications',
        async () => {
            const response = await apiClient.get('/applications/')
            return response.data
        }
    )

    const deleteApplication = async (applicationId: string) => {
        if (!confirm('Are you sure you want to delete this application?')) {
            return
        }

        try {
            await apiClient.delete(`/applications/${applicationId}`)
            refetch()
        } catch (error) {
            console.error('Error deleting application:', error)
            alert('Error deleting application. Please try again.')
        }
    }

    const filteredApplications = applications?.filter((app: Application) =>
        selectedStatus === 'all' || app.status === selectedStatus
    ) || []

    const statusCounts = applications?.reduce((counts: any, app: Application) => {
        counts[app.status] = (counts[app.status] || 0) + 1
        counts.total = (counts.total || 0) + 1
        return counts
    }, {}) || {}

    return (
        <div className="space-y-6">
            <div>
                <h1 className="text-2xl font-bold text-gray-900">My Applications</h1>
                <p className="text-gray-600">Track your job applications and their status</p>
            </div>

            {/* Status Overview */}
            <div className="grid grid-cols-2 md:grid-cols-5 gap-4">
                <div className="card text-center">
                    <div className="text-2xl font-bold text-gray-900">{statusCounts.total || 0}</div>
                    <div className="text-sm text-gray-500">Total</div>
                </div>
                <div className="card text-center">
                    <div className="text-2xl font-bold text-blue-600">{statusCounts.applied || 0}</div>
                    <div className="text-sm text-gray-500">Applied</div>
                </div>
                <div className="card text-center">
                    <div className="text-2xl font-bold text-yellow-600">{statusCounts.reviewed || 0}</div>
                    <div className="text-sm text-gray-500">Under Review</div>
                </div>
                <div className="card text-center">
                    <div className="text-2xl font-bold text-purple-600">{statusCounts.interviewed || 0}</div>
                    <div className="text-sm text-gray-500">Interviewed</div>
                </div>
                <div className="card text-center">
                    <div className="text-2xl font-bold text-green-600">{statusCounts.accepted || 0}</div>
                    <div className="text-sm text-gray-500">Accepted</div>
                </div>
            </div>

            {/* Status Filter */}
            <div className="flex flex-wrap gap-2">
                <button
                    onClick={() => setSelectedStatus('all')}
                    className={`px-4 py-2 rounded-full text-sm font-medium ${selectedStatus === 'all'
                            ? 'bg-blue-100 text-blue-800'
                            : 'bg-gray-100 text-gray-700 hover:bg-gray-200'
                        }`}
                >
                    All ({statusCounts.total || 0})
                </button>
                {Object.entries(statusConfig).map(([status, config]) => (
                    <button
                        key={status}
                        onClick={() => setSelectedStatus(status)}
                        className={`px-4 py-2 rounded-full text-sm font-medium ${selectedStatus === status
                                ? config.color
                                : 'bg-gray-100 text-gray-700 hover:bg-gray-200'
                            }`}
                    >
                        {config.label} ({statusCounts[status] || 0})
                    </button>
                ))}
            </div>

            {/* Applications List */}
            <div className="space-y-4">
                {isLoading ? (
                    <div className="space-y-4">
                        {[...Array(3)].map((_, i) => (
                            <div key={i} className="card animate-pulse">
                                <div className="h-4 bg-gray-200 rounded w-3/4 mb-2"></div>
                                <div className="h-3 bg-gray-200 rounded w-1/2 mb-4"></div>
                                <div className="h-3 bg-gray-200 rounded w-full"></div>
                            </div>
                        ))}
                    </div>
                ) : filteredApplications.length > 0 ? (
                    filteredApplications.map((application: Application) => {
                        const statusInfo = statusConfig[application.status as keyof typeof statusConfig] || statusConfig.applied
                        const StatusIcon = statusInfo.icon

                        return (
                            <div key={application.id} className="card">
                                <div className="flex justify-between items-start mb-4">
                                    <div className="flex-1">
                                        <h3 className="text-lg font-semibold text-gray-900 mb-2">
                                            {application.job_posting.title}
                                        </h3>
                                        <p className="text-gray-600 mb-2">
                                            {application.job_posting.company} • {application.job_posting.location}
                                        </p>
                                        <div className="flex items-center space-x-4 text-sm text-gray-500">
                                            <span>
                                                Applied {formatDistanceToNow(new Date(application.applied_at), { addSuffix: true })}
                                            </span>
                                            {application.auto_applied && (
                                                <span className="badge badge-warning">Auto Applied</span>
                                            )}
                                        </div>
                                    </div>
                                    <div className="ml-4 flex items-center space-x-2">
                                        <span className={`badge ${statusInfo.color}`}>
                                            <StatusIcon className="h-4 w-4 mr-1" />
                                            {statusInfo.label}
                                        </span>
                                    </div>
                                </div>

                                {application.cover_letter && (
                                    <div className="mb-4">
                                        <h4 className="text-sm font-medium text-gray-700 mb-2">Cover Letter:</h4>
                                        <p className="text-sm text-gray-600 line-clamp-3">
                                            {application.cover_letter}
                                        </p>
                                    </div>
                                )}

                                <div className="flex justify-between items-center">
                                    <div className="flex space-x-2">
                                        {application.job_posting.url && (
                                            <a
                                                href={application.job_posting.url}
                                                target="_blank"
                                                rel="noopener noreferrer"
                                                className="btn btn-secondary"
                                            >
                                                View Job
                                            </a>
                                        )}
                                    </div>
                                    <div className="flex space-x-2">
                                        <button
                                            onClick={() => deleteApplication(application.id)}
                                            className="btn btn-danger flex items-center"
                                        >
                                            <TrashIcon className="h-4 w-4 mr-1" />
                                            Delete
                                        </button>
                                    </div>
                                </div>
                            </div>
                        )
                    })
                ) : (
                    <div className="text-center py-12">
                        <DocumentTextIcon className="mx-auto h-12 w-12 text-gray-400" />
                        <h3 className="mt-2 text-sm font-medium text-gray-900">No applications found</h3>
                        <p className="mt-1 text-sm text-gray-500">
                            {selectedStatus === 'all'
                                ? "You haven't applied to any jobs yet."
                                : `No applications with status "${selectedStatus}" found.`
                            }
                        </p>
                        <div className="mt-6">
                            <a
                                href="/dashboard/jobs"
                                className="btn btn-primary"
                            >
                                Browse Jobs
                            </a>
                        </div>
                    </div>
                )}
            </div>
        </div>
    )
}
