'use client'

import { useState, useEffect } from 'react'
import { useQuery } from 'react-query'
import Link from 'next/link'
import { formatDistanceToNow } from 'date-fns'
import { MagnifyingGlassIcon, FunnelIcon } from '@heroicons/react/24/outline'
import apiClient from '../../../lib/api'

interface Job {
    id: string
    title: string
    company: string
    location: string
    description: string
    requirements: string
    salary_min: number
    salary_max: number
    salary_currency: string
    job_type: string
    remote: boolean
    url: string
    skills_required: string[]
    experience_level: string
    created_at: string
}

interface JobRecommendation {
    job: Job
    match_reasons: string[]
    confidence_score: number
}

export default function JobsPage() {
    const [searchQuery, setSearchQuery] = useState('')
    const [location, setLocation] = useState('')
    const [jobType, setJobType] = useState('')
    const [remote, setRemote] = useState<boolean | null>(null)
    const [showFilters, setShowFilters] = useState(false)
    const [activeTab, setActiveTab] = useState<'recommended' | 'search'>('recommended')

    const { data: recommendedJobs, isLoading: recommendedLoading } = useQuery(
        'recommended-jobs',
        async () => {
            const response = await apiClient.get('/jobs/recommended?limit=20')
            return response.data
        },
        {
            enabled: activeTab === 'recommended'
        }
    )

    const { data: searchResults, isLoading: searchLoading, refetch: searchJobs } = useQuery(
        'job-search',
        async () => {
            const params = new URLSearchParams()
            if (searchQuery) params.append('query', searchQuery)
            if (location) params.append('location', location)
            if (jobType) params.append('job_type', jobType)
            if (remote !== null) params.append('remote', remote.toString())

            const response = await apiClient.get(`/jobs/search?${params.toString()}`)
            return response.data
        },
        {
            enabled: false
        }
    )

    const handleSearch = () => {
        if (activeTab === 'search') {
            searchJobs()
        }
    }

    const applyToJob = async (jobId: string) => {
        try {
            await apiClient.post('/applications/apply', {
                job_posting_id: jobId,
                cover_letter: '',
                auto_applied: false
            })
            // Show success message
            alert('Application submitted successfully!')
        } catch (error) {
            console.error('Error applying to job:', error)
            alert('Error applying to job. Please try again.')
        }
    }

    const renderJobCard = (job: Job | JobRecommendation, isRecommended = false) => {
        const jobData = isRecommended ? (job as JobRecommendation).job : job as Job
        const matchScore = isRecommended ? (job as JobRecommendation).confidence_score : null
        const matchReasons = isRecommended ? (job as JobRecommendation).match_reasons : []

        return (
            <div key={jobData.id} className="card hover:shadow-lg transition-shadow">
                <div className="flex justify-between items-start mb-4">
                    <div className="flex-1">
                        <h3 className="text-lg font-semibold text-gray-900 mb-2">
                            {jobData.title}
                        </h3>
                        <p className="text-gray-600 mb-2">
                            {jobData.company} • {jobData.location}
                        </p>
                        {jobData.salary_min && (
                            <p className="text-sm text-gray-500 mb-2">
                                ${jobData.salary_min.toLocaleString()} - ${jobData.salary_max?.toLocaleString() || 'N/A'} {jobData.salary_currency}
                            </p>
                        )}
                    </div>
                    <div className="ml-4 flex flex-col items-end">
                        {matchScore && (
                            <span className="badge badge-primary mb-2">
                                {Math.round(matchScore * 100)}% match
                            </span>
                        )}
                        <span className="text-sm text-gray-500">
                            {formatDistanceToNow(new Date(jobData.created_at), { addSuffix: true })}
                        </span>
                    </div>
                </div>

                <p className="text-gray-700 mb-4 line-clamp-3">
                    {jobData.description}
                </p>

                {jobData.skills_required && jobData.skills_required.length > 0 && (
                    <div className="mb-4">
                        <div className="flex flex-wrap gap-2">
                            {jobData.skills_required.slice(0, 5).map((skill, index) => (
                                <span key={index} className="badge badge-secondary">
                                    {skill}
                                </span>
                            ))}
                            {jobData.skills_required.length > 5 && (
                                <span className="badge badge-secondary">
                                    +{jobData.skills_required.length - 5} more
                                </span>
                            )}
                        </div>
                    </div>
                )}

                {matchReasons.length > 0 && (
                    <div className="mb-4">
                        <p className="text-sm font-medium text-gray-700 mb-2">Why it matches:</p>
                        <ul className="text-sm text-gray-600 space-y-1">
                            {matchReasons.slice(0, 3).map((reason, index) => (
                                <li key={index} className="flex items-center">
                                    <span className="w-1 h-1 bg-gray-400 rounded-full mr-2"></span>
                                    {reason}
                                </li>
                            ))}
                        </ul>
                    </div>
                )}

                <div className="flex justify-between items-center">
                    <div className="flex space-x-2">
                        <button
                            onClick={() => applyToJob(jobData.id)}
                            className="btn btn-primary"
                        >
                            Apply Now
                        </button>
                        {jobData.url && (
                            <a
                                href={jobData.url}
                                target="_blank"
                                rel="noopener noreferrer"
                                className="btn btn-secondary"
                            >
                                View Original
                            </a>
                        )}
                    </div>
                    <div className="flex items-center space-x-2">
                        {jobData.remote && (
                            <span className="badge badge-success">Remote</span>
                        )}
                        {jobData.job_type && (
                            <span className="badge badge-warning">{jobData.job_type}</span>
                        )}
                    </div>
                </div>
            </div>
        )
    }

    return (
        <div className="space-y-6">
            <div>
                <h1 className="text-2xl font-bold text-gray-900">Job Opportunities</h1>
                <p className="text-gray-600">Find and apply to jobs that match your profile</p>
            </div>

            {/* Tabs */}
            <div className="border-b border-gray-200">
                <nav className="-mb-px flex space-x-8">
                    <button
                        onClick={() => setActiveTab('recommended')}
                        className={`py-2 px-1 border-b-2 font-medium text-sm ${activeTab === 'recommended'
                                ? 'border-blue-500 text-blue-600'
                                : 'border-transparent text-gray-500 hover:text-gray-700 hover:border-gray-300'
                            }`}
                    >
                        Recommended Jobs
                    </button>
                    <button
                        onClick={() => setActiveTab('search')}
                        className={`py-2 px-1 border-b-2 font-medium text-sm ${activeTab === 'search'
                                ? 'border-blue-500 text-blue-600'
                                : 'border-transparent text-gray-500 hover:text-gray-700 hover:border-gray-300'
                            }`}
                    >
                        Search Jobs
                    </button>
                </nav>
            </div>

            {/* Search and Filters */}
            {activeTab === 'search' && (
                <div className="card">
                    <div className="flex flex-col sm:flex-row gap-4">
                        <div className="flex-1">
                            <div className="relative">
                                <MagnifyingGlassIcon className="absolute left-3 top-1/2 transform -translate-y-1/2 h-5 w-5 text-gray-400" />
                                <input
                                    type="text"
                                    placeholder="Search jobs..."
                                    value={searchQuery}
                                    onChange={(e) => setSearchQuery(e.target.value)}
                                    className="input pl-10"
                                />
                            </div>
                        </div>
                        <div className="flex gap-2">
                            <input
                                type="text"
                                placeholder="Location"
                                value={location}
                                onChange={(e) => setLocation(e.target.value)}
                                className="input"
                            />
                            <button
                                onClick={() => setShowFilters(!showFilters)}
                                className="btn btn-secondary flex items-center"
                            >
                                <FunnelIcon className="h-4 w-4 mr-2" />
                                Filters
                            </button>
                            <button
                                onClick={handleSearch}
                                className="btn btn-primary"
                            >
                                Search
                            </button>
                        </div>
                    </div>

                    {showFilters && (
                        <div className="mt-4 grid grid-cols-1 sm:grid-cols-3 gap-4">
                            <div>
                                <label className="label">Job Type</label>
                                <select
                                    value={jobType}
                                    onChange={(e) => setJobType(e.target.value)}
                                    className="input"
                                >
                                    <option value="">All Types</option>
                                    <option value="full-time">Full Time</option>
                                    <option value="part-time">Part Time</option>
                                    <option value="contract">Contract</option>
                                    <option value="internship">Internship</option>
                                </select>
                            </div>
                            <div>
                                <label className="label">Remote Work</label>
                                <select
                                    value={remote === null ? '' : remote.toString()}
                                    onChange={(e) => setRemote(e.target.value === '' ? null : e.target.value === 'true')}
                                    className="input"
                                >
                                    <option value="">All</option>
                                    <option value="true">Remote Only</option>
                                    <option value="false">On-site Only</option>
                                </select>
                            </div>
                        </div>
                    )}
                </div>
            )}

            {/* Job Listings */}
            <div className="space-y-4">
                {activeTab === 'recommended' && (
                    <>
                        {recommendedLoading ? (
                            <div className="space-y-4">
                                {[...Array(3)].map((_, i) => (
                                    <div key={i} className="card animate-pulse">
                                        <div className="h-4 bg-gray-200 rounded w-3/4 mb-2"></div>
                                        <div className="h-3 bg-gray-200 rounded w-1/2 mb-4"></div>
                                        <div className="h-3 bg-gray-200 rounded w-full"></div>
                                    </div>
                                ))}
                            </div>
                        ) : recommendedJobs && recommendedJobs.length > 0 ? (
                            recommendedJobs.map((job: JobRecommendation) => renderJobCard(job, true))
                        ) : (
                            <div className="text-center py-12">
                                <p className="text-gray-500">No recommended jobs found</p>
                                <p className="text-sm text-gray-400 mt-1">
                                    Upload your resume to get personalized job recommendations
                                </p>
                            </div>
                        )}
                    </>
                )}

                {activeTab === 'search' && (
                    <>
                        {searchLoading ? (
                            <div className="space-y-4">
                                {[...Array(3)].map((_, i) => (
                                    <div key={i} className="card animate-pulse">
                                        <div className="h-4 bg-gray-200 rounded w-3/4 mb-2"></div>
                                        <div className="h-3 bg-gray-200 rounded w-1/2 mb-4"></div>
                                        <div className="h-3 bg-gray-200 rounded w-full"></div>
                                    </div>
                                ))}
                            </div>
                        ) : searchResults && searchResults.length > 0 ? (
                            searchResults.map((job: Job) => renderJobCard(job, false))
                        ) : (
                            <div className="text-center py-12">
                                <p className="text-gray-500">No jobs found</p>
                                <p className="text-sm text-gray-400 mt-1">
                                    Try adjusting your search criteria
                                </p>
                            </div>
                        )}
                    </>
                )}
            </div>
        </div>
    )
}
