'use client'

import { useState, useEffect } from 'react'
import { MagnifyingGlassIcon, EyeIcon, CheckCircleIcon, XCircleIcon } from '@heroicons/react/24/outline'

interface Application {
    id: string
    jobTitle: string
    company: string
    applicantName: string
    applicantEmail: string
    status: 'pending' | 'reviewed' | 'accepted' | 'rejected'
    appliedAt: string
    resumeUrl?: string
    coverLetter?: string
}

export default function ApplicationOverview() {
    const [applications, setApplications] = useState<Application[]>([])
    const [loading, setLoading] = useState(true)
    const [searchTerm, setSearchTerm] = useState('')
    const [statusFilter, setStatusFilter] = useState('all')

    useEffect(() => {
        fetchApplications()
    }, [])

    const fetchApplications = async () => {
        try {
            // Mock data for now - will be replaced with actual API calls
            setTimeout(() => {
                setApplications([
                    {
                        id: '1',
                        jobTitle: 'Senior Frontend Developer',
                        company: 'Tech Corp',
                        applicantName: 'John Doe',
                        applicantEmail: 'john@example.com',
                        status: 'pending',
                        appliedAt: '2024-01-20',
                        resumeUrl: '/resume1.pdf',
                        coverLetter: 'I am very interested in this position...'
                    },
                    {
                        id: '2',
                        jobTitle: 'Product Manager',
                        company: 'Innovation Labs',
                        applicantName: 'Jane Smith',
                        applicantEmail: 'jane@example.com',
                        status: 'reviewed',
                        appliedAt: '2024-01-19',
                        resumeUrl: '/resume2.pdf',
                        coverLetter: 'With 5 years of experience...'
                    },
                    {
                        id: '3',
                        jobTitle: 'UX Designer',
                        company: 'Design Studio',
                        applicantName: 'Bob Johnson',
                        applicantEmail: 'bob@example.com',
                        status: 'accepted',
                        appliedAt: '2024-01-18',
                        resumeUrl: '/resume3.pdf'
                    },
                    {
                        id: '4',
                        jobTitle: 'Backend Engineer',
                        company: 'Data Systems Inc',
                        applicantName: 'Alice Brown',
                        applicantEmail: 'alice@example.com',
                        status: 'rejected',
                        appliedAt: '2024-01-17',
                        resumeUrl: '/resume4.pdf'
                    }
                ])
                setLoading(false)
            }, 1000)
        } catch (error) {
            console.error('Error fetching applications:', error)
            setLoading(false)
        }
    }

    const handleApplicationAction = async (applicationId: string, action: string) => {
        // Mock implementation - will be replaced with actual API calls
        console.log(`Performing ${action} on application ${applicationId}`)
        // Refresh applications list after action
        fetchApplications()
    }

    const getStatusColor = (status: string) => {
        switch (status) {
            case 'pending':
                return 'bg-yellow-100 text-yellow-800'
            case 'reviewed':
                return 'bg-blue-100 text-blue-800'
            case 'accepted':
                return 'bg-green-100 text-green-800'
            case 'rejected':
                return 'bg-red-100 text-red-800'
            default:
                return 'bg-gray-100 text-gray-800'
        }
    }

    const getStatusIcon = (status: string) => {
        switch (status) {
            case 'accepted':
                return <CheckCircleIcon className="h-4 w-4" />
            case 'rejected':
                return <XCircleIcon className="h-4 w-4" />
            default:
                return null
        }
    }

    const filteredApplications = applications.filter(application => {
        const matchesSearch = 
            application.jobTitle.toLowerCase().includes(searchTerm.toLowerCase()) ||
            application.company.toLowerCase().includes(searchTerm.toLowerCase()) ||
            application.applicantName.toLowerCase().includes(searchTerm.toLowerCase()) ||
            application.applicantEmail.toLowerCase().includes(searchTerm.toLowerCase())
        
        const matchesStatus = statusFilter === 'all' || application.status === statusFilter
        
        return matchesSearch && matchesStatus
    })

    if (loading) {
        return (
            <div className="bg-white rounded-lg shadow">
                <div className="px-6 py-4 border-b border-gray-200">
                    <div className="h-6 bg-gray-200 rounded w-32 animate-pulse"></div>
                </div>
                <div className="px-6 py-4">
                    <div className="animate-pulse space-y-4">
                        {[...Array(5)].map((_, i) => (
                            <div key={i} className="flex items-center justify-between py-3 border-b border-gray-200">
                                <div>
                                    <div className="h-4 bg-gray-200 rounded w-48 mb-1"></div>
                                    <div className="h-3 bg-gray-200 rounded w-32"></div>
                                </div>
                                <div className="flex space-x-2">
                                    <div className="w-16 h-6 bg-gray-200 rounded"></div>
                                    <div className="w-8 h-8 bg-gray-200 rounded"></div>
                                </div>
                            </div>
                        ))}
                    </div>
                </div>
            </div>
        )
    }

    return (
        <div className="bg-white rounded-lg shadow">
            <div className="px-6 py-4 border-b border-gray-200">
                <div className="flex flex-col sm:flex-row sm:items-center sm:justify-between space-y-4 sm:space-y-0">
                    <h3 className="text-lg font-medium text-gray-900">Applications</h3>
                    <div className="flex flex-col sm:flex-row space-y-2 sm:space-y-0 sm:space-x-4">
                        <div className="relative">
                            <MagnifyingGlassIcon className="absolute left-3 top-1/2 transform -translate-y-1/2 h-4 w-4 text-gray-400" />
                            <input
                                type="text"
                                placeholder="Search applications..."
                                className="pl-10 pr-4 py-2 border border-gray-300 rounded-md text-sm focus:outline-none focus:ring-2 focus:ring-primary-500 focus:border-primary-500"
                                value={searchTerm}
                                onChange={(e) => setSearchTerm(e.target.value)}
                            />
                        </div>
                        <select
                            className="px-3 py-2 border border-gray-300 rounded-md text-sm focus:outline-none focus:ring-2 focus:ring-primary-500 focus:border-primary-500"
                            value={statusFilter}
                            onChange={(e) => setStatusFilter(e.target.value)}
                        >
                            <option value="all">All Status</option>
                            <option value="pending">Pending</option>
                            <option value="reviewed">Reviewed</option>
                            <option value="accepted">Accepted</option>
                            <option value="rejected">Rejected</option>
                        </select>
                    </div>
                </div>
            </div>
            <div className="px-6 py-4">
                <div className="overflow-x-auto">
                    <table className="min-w-full divide-y divide-gray-200">
                        <thead>
                            <tr>
                                <th className="px-6 py-3 text-left text-xs font-medium text-gray-500 uppercase tracking-wider">
                                    Job Details
                                </th>
                                <th className="px-6 py-3 text-left text-xs font-medium text-gray-500 uppercase tracking-wider">
                                    Applicant
                                </th>
                                <th className="px-6 py-3 text-left text-xs font-medium text-gray-500 uppercase tracking-wider">
                                    Status
                                </th>
                                <th className="px-6 py-3 text-left text-xs font-medium text-gray-500 uppercase tracking-wider">
                                    Applied Date
                                </th>
                                <th className="px-6 py-3 text-left text-xs font-medium text-gray-500 uppercase tracking-wider">
                                    Actions
                                </th>
                            </tr>
                        </thead>
                        <tbody className="bg-white divide-y divide-gray-200">
                            {filteredApplications.map((application) => (
                                <tr key={application.id}>
                                    <td className="px-6 py-4 whitespace-nowrap">
                                        <div>
                                            <div className="text-sm font-medium text-gray-900">{application.jobTitle}</div>
                                            <div className="text-sm text-gray-500">{application.company}</div>
                                        </div>
                                    </td>
                                    <td className="px-6 py-4 whitespace-nowrap">
                                        <div>
                                            <div className="text-sm font-medium text-gray-900">{application.applicantName}</div>
                                            <div className="text-sm text-gray-500">{application.applicantEmail}</div>
                                        </div>
                                    </td>
                                    <td className="px-6 py-4 whitespace-nowrap">
                                        <span className={`inline-flex items-center px-2.5 py-0.5 rounded-full text-xs font-medium ${getStatusColor(application.status)}`}>
                                            {getStatusIcon(application.status)}
                                            <span className="ml-1">{application.status}</span>
                                        </span>
                                    </td>
                                    <td className="px-6 py-4 whitespace-nowrap text-sm text-gray-500">
                                        {new Date(application.appliedAt).toLocaleDateString()}
                                    </td>
                                    <td className="px-6 py-4 whitespace-nowrap text-sm font-medium">
                                        <div className="flex space-x-2">
                                            <button
                                                onClick={() => handleApplicationAction(application.id, 'view')}
                                                className="text-blue-600 hover:text-blue-900"
                                                title="View Application"
                                            >
                                                <EyeIcon className="h-4 w-4" />
                                            </button>
                                            {application.status === 'pending' && (
                                                <>
                                                    <button
                                                        onClick={() => handleApplicationAction(application.id, 'accept')}
                                                        className="text-green-600 hover:text-green-900"
                                                        title="Accept Application"
                                                    >
                                                        <CheckCircleIcon className="h-4 w-4" />
                                                    </button>
                                                    <button
                                                        onClick={() => handleApplicationAction(application.id, 'reject')}
                                                        className="text-red-600 hover:text-red-900"
                                                        title="Reject Application"
                                                    >
                                                        <XCircleIcon className="h-4 w-4" />
                                                    </button>
                                                </>
                                            )}
                                        </div>
                                    </td>
                                </tr>
                            ))}
                        </tbody>
                    </table>
                </div>
            </div>
        </div>
    )
}