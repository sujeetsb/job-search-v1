'use client'

import { useState, useCallback } from 'react'
import { useQuery } from 'react-query'
import { useDropzone } from 'react-dropzone'
import {
    DocumentArrowUpIcon,
    DocumentTextIcon,
    TrashIcon,
    CheckCircleIcon,
    ExclamationTriangleIcon
} from '@heroicons/react/24/outline'
import toast from 'react-hot-toast'
import apiClient from '../../../lib/api'

interface Resume {
    id: string
    filename: string
    file_size: number
    parsed_data: any
    created_at: string
}

export default function ProfilePage() {
    const [isUploading, setIsUploading] = useState(false)
    const [uploadProgress, setUploadProgress] = useState(0)

    const { data: resumes, isLoading, refetch } = useQuery(
        'user-resumes',
        async () => {
            const response = await apiClient.get('/resume/')
            return response.data
        }
    )

    const onDrop = useCallback(async (acceptedFiles: File[]) => {
        const file = acceptedFiles[0]
        if (!file) return

        // Validate file type
        const allowedTypes = ['.pdf', '.doc', '.docx']
        const fileExtension = '.' + file.name.split('.').pop()?.toLowerCase()
        if (!allowedTypes.includes(fileExtension)) {
            toast.error('Invalid file type. Only PDF, DOC, and DOCX files are allowed.')
            return
        }

        // Validate file size (10MB max)
        if (file.size > 10 * 1024 * 1024) {
            toast.error('File too large. Maximum size is 10MB.')
            return
        }

        setIsUploading(true)
        setUploadProgress(0)

        try {
            const formData = new FormData()
            formData.append('file', file)

            // Simulate upload progress
            const progressInterval = setInterval(() => {
                setUploadProgress(prev => Math.min(prev + 10, 90))
            }, 200)

            const response = await apiClient.post('/resume/upload', formData, {
                headers: {
                    'Content-Type': 'multipart/form-data',
                },
                onUploadProgress: (progressEvent) => {
                    if (progressEvent.total) {
                        const progress = Math.round((progressEvent.loaded * 100) / progressEvent.total)
                        setUploadProgress(progress)
                    }
                }
            })

            clearInterval(progressInterval)
            setUploadProgress(100)

            toast.success('Resume uploaded and parsed successfully!')
            refetch()
        } catch (error: any) {
            toast.error(error.response?.data?.detail || 'Error uploading resume')
        } finally {
            setIsUploading(false)
            setUploadProgress(0)
        }
    }, [refetch])

    const { getRootProps, getInputProps, isDragActive } = useDropzone({
        onDrop,
        accept: {
            'application/pdf': ['.pdf'],
            'application/msword': ['.doc'],
            'application/vnd.openxmlformats-officedocument.wordprocessingml.document': ['.docx']
        },
        multiple: false
    })

    const deleteResume = async (resumeId: string) => {
        if (!confirm('Are you sure you want to delete this resume?')) {
            return
        }

        try {
            await apiClient.delete(`/resume/${resumeId}`)
            toast.success('Resume deleted successfully!')
            refetch()
        } catch (error: any) {
            toast.error(error.response?.data?.detail || 'Error deleting resume')
        }
    }

    const formatFileSize = (bytes: number) => {
        if (bytes === 0) return '0 Bytes'
        const k = 1024
        const sizes = ['Bytes', 'KB', 'MB', 'GB']
        const i = Math.floor(Math.log(bytes) / Math.log(k))
        return parseFloat((bytes / Math.pow(k, i)).toFixed(2)) + ' ' + sizes[i]
    }

    return (
        <div className="space-y-6">
            <div>
                <h1 className="text-2xl font-bold text-gray-900">Resume Management</h1>
                <p className="text-gray-600">Upload and manage your resumes for better job matching</p>
            </div>

            {/* Upload Section */}
            <div className="card">
                <h3 className="text-lg font-medium text-gray-900 mb-4">Upload Resume</h3>

                <div
                    {...getRootProps()}
                    className={`border-2 border-dashed rounded-lg p-8 text-center cursor-pointer transition-colors ${isDragActive
                            ? 'border-blue-400 bg-blue-50'
                            : 'border-gray-300 hover:border-gray-400'
                        } ${isUploading ? 'pointer-events-none opacity-50' : ''}`}
                >
                    <input {...getInputProps()} />
                    <DocumentArrowUpIcon className="mx-auto h-12 w-12 text-gray-400" />
                    <div className="mt-4">
                        <p className="text-lg font-medium text-gray-900">
                            {isDragActive ? 'Drop your resume here' : 'Drag and drop your resume here'}
                        </p>
                        <p className="text-sm text-gray-500 mt-1">
                            or click to browse files
                        </p>
                        <p className="text-xs text-gray-400 mt-2">
                            Supports PDF, DOC, DOCX files up to 10MB
                        </p>
                    </div>
                </div>

                {isUploading && (
                    <div className="mt-4">
                        <div className="flex items-center justify-between text-sm text-gray-600 mb-2">
                            <span>Uploading...</span>
                            <span>{uploadProgress}%</span>
                        </div>
                        <div className="w-full bg-gray-200 rounded-full h-2">
                            <div
                                className="bg-blue-600 h-2 rounded-full transition-all duration-300"
                                style={{ width: `${uploadProgress}%` }}
                            ></div>
                        </div>
                    </div>
                )}
            </div>

            {/* Resumes List */}
            <div className="card">
                <h3 className="text-lg font-medium text-gray-900 mb-4">Your Resumes</h3>

                {isLoading ? (
                    <div className="space-y-4">
                        {[...Array(2)].map((_, i) => (
                            <div key={i} className="border border-gray-200 rounded-lg p-4 animate-pulse">
                                <div className="h-4 bg-gray-200 rounded w-3/4 mb-2"></div>
                                <div className="h-3 bg-gray-200 rounded w-1/2"></div>
                            </div>
                        ))}
                    </div>
                ) : resumes && resumes.length > 0 ? (
                    <div className="space-y-4">
                        {resumes.map((resume: Resume) => (
                            <div key={resume.id} className="border border-gray-200 rounded-lg p-4">
                                <div className="flex items-start justify-between">
                                    <div className="flex items-start space-x-3">
                                        <DocumentTextIcon className="h-8 w-8 text-blue-500 flex-shrink-0 mt-1" />
                                        <div className="flex-1">
                                            <h4 className="text-sm font-medium text-gray-900">{resume.filename}</h4>
                                            <p className="text-sm text-gray-500">
                                                {formatFileSize(resume.file_size)} •
                                                Uploaded {new Date(resume.created_at).toLocaleDateString()}
                                            </p>

                                            {resume.parsed_data ? (
                                                <div className="mt-3">
                                                    <div className="flex items-center text-sm text-green-600 mb-2">
                                                        <CheckCircleIcon className="h-4 w-4 mr-1" />
                                                        Successfully parsed
                                                    </div>

                                                    {resume.parsed_data.skills && resume.parsed_data.skills.length > 0 && (
                                                        <div className="mb-2">
                                                            <p className="text-xs font-medium text-gray-700 mb-1">Skills detected:</p>
                                                            <div className="flex flex-wrap gap-1">
                                                                {resume.parsed_data.skills.slice(0, 8).map((skill: string, index: number) => (
                                                                    <span key={index} className="badge badge-secondary text-xs">
                                                                        {skill}
                                                                    </span>
                                                                ))}
                                                                {resume.parsed_data.skills.length > 8 && (
                                                                    <span className="badge badge-secondary text-xs">
                                                                        +{resume.parsed_data.skills.length - 8} more
                                                                    </span>
                                                                )}
                                                            </div>
                                                        </div>
                                                    )}

                                                    {resume.parsed_data.experience_years > 0 && (
                                                        <p className="text-xs text-gray-600">
                                                            Experience: {resume.parsed_data.experience_years} years
                                                        </p>
                                                    )}
                                                </div>
                                            ) : (
                                                <div className="mt-3">
                                                    <div className="flex items-center text-sm text-yellow-600">
                                                        <ExclamationTriangleIcon className="h-4 w-4 mr-1" />
                                                        Parsing in progress...
                                                    </div>
                                                </div>
                                            )}
                                        </div>
                                    </div>

                                    <button
                                        onClick={() => deleteResume(resume.id)}
                                        className="text-red-600 hover:text-red-800 p-1"
                                        title="Delete resume"
                                    >
                                        <TrashIcon className="h-4 w-4" />
                                    </button>
                                </div>
                            </div>
                        ))}
                    </div>
                ) : (
                    <div className="text-center py-8">
                        <DocumentTextIcon className="mx-auto h-12 w-12 text-gray-400" />
                        <h3 className="mt-2 text-sm font-medium text-gray-900">No resumes uploaded</h3>
                        <p className="mt-1 text-sm text-gray-500">
                            Upload your first resume to get started with job matching.
                        </p>
                    </div>
                )}
            </div>

            {/* Tips */}
            <div className="card bg-blue-50 border-blue-200">
                <h3 className="text-lg font-medium text-blue-900 mb-3">Tips for Better Job Matching</h3>
                <ul className="text-sm text-blue-800 space-y-2">
                    <li>• Use a clear, well-formatted resume with standard sections</li>
                    <li>• Include specific skills and technologies you know</li>
                    <li>• Mention your years of experience clearly</li>
                    <li>• List your education and certifications</li>
                    <li>• Keep your resume up to date with your latest skills</li>
                </ul>
            </div>
        </div>
    )
}
