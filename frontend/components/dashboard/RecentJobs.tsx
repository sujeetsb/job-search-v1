'use client'

import { useQuery } from 'react-query'
import Link from 'next/link'
import { formatDistanceToNow } from 'date-fns'
import apiClient from '../../lib/api'

export default function RecentJobs() {
    const { data: jobs, isLoading } = useQuery('recommended-jobs', async () => {
        const response = await apiClient.get('/jobs/recommended?limit=5')
        return response.data
    })

    if (isLoading) {
        return (
            <div className="card">
                <h3 className="text-lg font-medium text-gray-900 mb-4">Recent Job Matches</h3>
                <div className="space-y-3">
                    {[...Array(3)].map((_, i) => (
                        <div key={i} className="animate-pulse">
                            <div className="h-4 bg-gray-200 rounded w-3/4 mb-2"></div>
                            <div className="h-3 bg-gray-200 rounded w-1/2"></div>
                        </div>
                    ))}
                </div>
            </div>
        )
    }

    return (
        <div className="card">
            <div className="flex items-center justify-between mb-4">
                <h3 className="text-lg font-medium text-gray-900">Recent Job Matches</h3>
                <Link
                    href="/dashboard/jobs"
                    className="text-sm text-primary-600 hover:text-primary-500"
                >
                    View all
                </Link>
            </div>

            <div className="space-y-4">
                {jobs?.map((job: any) => (
                    <div key={job.job.id} className="border border-gray-200 rounded-lg p-4 hover:bg-gray-50">
                        <div className="flex items-start justify-between">
                            <div className="flex-1">
                                <h4 className="text-sm font-medium text-gray-900">
                                    {job.job.title}
                                </h4>
                                <p className="text-sm text-gray-600 mt-1">
                                    {job.job.company} • {job.job.location}
                                </p>
                                <div className="mt-2">
                                    <span className="inline-flex items-center px-2.5 py-0.5 rounded-full text-xs font-medium bg-green-100 text-green-800">
                                        {Math.round(job.confidence_score * 100)}% match
                                    </span>
                                </div>
                            </div>
                            <div className="ml-4 flex-shrink-0">
                                <Link
                                    href={job.job.url || '#'}
                                    target="_blank"
                                    rel="noopener noreferrer"
                                    className="text-primary-600 hover:text-primary-500 text-sm font-medium"
                                >
                                    View Job
                                </Link>
                            </div>
                        </div>

                        {job.match_reasons && job.match_reasons.length > 0 && (
                            <div className="mt-3">
                                <p className="text-xs text-gray-500 mb-1">Why it matches:</p>
                                <ul className="text-xs text-gray-600 space-y-1">
                                    {job.match_reasons.slice(0, 2).map((reason: string, index: number) => (
                                        <li key={index} className="flex items-center">
                                            <span className="w-1 h-1 bg-gray-400 rounded-full mr-2"></span>
                                            {reason}
                                        </li>
                                    ))}
                                </ul>
                            </div>
                        )}
                    </div>
                ))}

                {(!jobs || jobs.length === 0) && (
                    <div className="text-center py-8">
                        <p className="text-gray-500">No job matches found</p>
                        <p className="text-sm text-gray-400 mt-1">
                            Upload your resume to get personalized job recommendations
                        </p>
                    </div>
                )}
            </div>
        </div>
    )
}
