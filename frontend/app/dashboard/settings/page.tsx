'use client'

import { useState, useEffect } from 'react'
import { useQuery } from 'react-query'
import { useForm } from 'react-hook-form'
import toast from 'react-hot-toast'
import {
    UserIcon,
    BellIcon,
    BriefcaseIcon,
    MapPinIcon,
    CurrencyDollarIcon,
    CogIcon
} from '@heroicons/react/24/outline'
import apiClient from '../../../lib/api'

interface UserProfile {
    id: string
    name: string
    email: string
    role: string
}

interface UserPreferences {
    job_types: string[]
    locations: string[]
    salary_min: number
    salary_max: number
    skills: string[]
    remote_only: boolean
    auto_apply_enabled: boolean
    email_notifications: boolean
}

const jobTypes = [
    'Full Time',
    'Part Time',
    'Contract',
    'Internship',
    'Freelance',
    'Temporary'
]

const commonSkills = [
    'Python', 'JavaScript', 'Java', 'C++', 'C#', 'PHP', 'Ruby', 'Go', 'Rust',
    'React', 'Angular', 'Vue', 'Node.js', 'Express', 'Django', 'Flask', 'FastAPI',
    'SQL', 'PostgreSQL', 'MySQL', 'MongoDB', 'Redis', 'Elasticsearch',
    'AWS', 'Azure', 'GCP', 'Docker', 'Kubernetes', 'Jenkins', 'Git',
    'Machine Learning', 'AI', 'Data Science', 'Pandas', 'NumPy', 'TensorFlow',
    'PyTorch', 'Scikit-learn', 'Tableau', 'Power BI', 'Excel'
]

export default function SettingsPage() {
    const [activeTab, setActiveTab] = useState<'profile' | 'preferences' | 'notifications'>('profile')
    const [isLoading, setIsLoading] = useState(false)

    const { data: userProfile, refetch: refetchProfile } = useQuery(
        'user-profile',
        async () => {
            const response = await apiClient.get('/auth/me')
            return response.data
        }
    )

    const { data: userPreferences, refetch: refetchPreferences } = useQuery(
        'user-preferences',
        async () => {
            const response = await apiClient.get('/preferences/')
            return response.data
        }
    )

    const { register: registerProfile, handleSubmit: handleSubmitProfile, formState: { errors: profileErrors } } = useForm({
        defaultValues: {
            name: userProfile?.name || '',
            email: userProfile?.email || ''
        }
    })

    const { register: registerPreferences, handleSubmit: handleSubmitPreferences, formState: { errors: preferencesErrors }, watch, setValue } = useForm({
        defaultValues: {
            job_types: userPreferences?.job_types || [],
            locations: userPreferences?.locations || [],
            salary_min: userPreferences?.salary_min || 0,
            salary_max: userPreferences?.salary_max || 0,
            skills: userPreferences?.skills || [],
            remote_only: userPreferences?.remote_only || false,
            auto_apply_enabled: userPreferences?.auto_apply_enabled || false,
            email_notifications: userPreferences?.email_notifications || true
        }
    })

    // Update form when data loads
    useEffect(() => {
        if (userProfile) {
            setValue('name', userProfile.name)
            setValue('email', userProfile.email)
        }
    }, [userProfile, setValue])

    useEffect(() => {
        if (userPreferences) {
            setValue('job_types', userPreferences.job_types || [])
            setValue('locations', userPreferences.locations || [])
            setValue('salary_min', userPreferences.salary_min || 0)
            setValue('salary_max', userPreferences.salary_max || 0)
            setValue('skills', userPreferences.skills || [])
            setValue('remote_only', userPreferences.remote_only || false)
            setValue('auto_apply_enabled', userPreferences.auto_apply_enabled || false)
            setValue('email_notifications', userPreferences.email_notifications || true)
        }
    }, [userPreferences, setValue])

    const onSubmitProfile = async (data: any) => {
        setIsLoading(true)
        try {
            await apiClient.put('/auth/update', data)
            toast.success('Profile updated successfully!')
            refetchProfile()
        } catch (error: any) {
            toast.error(error.response?.data?.detail || 'Error updating profile')
        } finally {
            setIsLoading(false)
        }
    }

    const onSubmitPreferences = async (data: any) => {
        setIsLoading(true)
        try {
            await apiClient.put('/preferences/', data)
            toast.success('Preferences updated successfully!')
            refetchPreferences()
        } catch (error: any) {
            toast.error(error.response?.data?.detail || 'Error updating preferences')
        } finally {
            setIsLoading(false)
        }
    }

    const addLocation = (location: string) => {
        if (location.trim() && !watch('locations').includes(location.trim())) {
            setValue('locations', [...watch('locations'), location.trim()])
        }
    }

    const removeLocation = (index: number) => {
        const locations = watch('locations')
        setValue('locations', locations.filter((_, i) => i !== index))
    }

    const addSkill = (skill: string) => {
        if (skill.trim() && !watch('skills').includes(skill.trim())) {
            setValue('skills', [...watch('skills'), skill.trim()])
        }
    }

    const removeSkill = (index: number) => {
        const skills = watch('skills')
        setValue('skills', skills.filter((_, i) => i !== index))
    }

    return (
        <div className="space-y-6">
            <div>
                <h1 className="text-2xl font-bold text-gray-900">Settings</h1>
                <p className="text-gray-600">Manage your account settings and preferences</p>
            </div>

            {/* Tabs */}
            <div className="border-b border-gray-200">
                <nav className="-mb-px flex space-x-8">
                    <button
                        onClick={() => setActiveTab('profile')}
                        className={`py-2 px-1 border-b-2 font-medium text-sm flex items-center ${activeTab === 'profile'
                                ? 'border-blue-500 text-blue-600'
                                : 'border-transparent text-gray-500 hover:text-gray-700 hover:border-gray-300'
                            }`}
                    >
                        <UserIcon className="h-4 w-4 mr-2" />
                        Profile
                    </button>
                    <button
                        onClick={() => setActiveTab('preferences')}
                        className={`py-2 px-1 border-b-2 font-medium text-sm flex items-center ${activeTab === 'preferences'
                                ? 'border-blue-500 text-blue-600'
                                : 'border-transparent text-gray-500 hover:text-gray-700 hover:border-gray-300'
                            }`}
                    >
                        <BriefcaseIcon className="h-4 w-4 mr-2" />
                        Job Preferences
                    </button>
                    <button
                        onClick={() => setActiveTab('notifications')}
                        className={`py-2 px-1 border-b-2 font-medium text-sm flex items-center ${activeTab === 'notifications'
                                ? 'border-blue-500 text-blue-600'
                                : 'border-transparent text-gray-500 hover:text-gray-700 hover:border-gray-300'
                            }`}
                    >
                        <BellIcon className="h-4 w-4 mr-2" />
                        Notifications
                    </button>
                </nav>
            </div>

            {/* Profile Tab */}
            {activeTab === 'profile' && (
                <div className="card">
                    <h3 className="text-lg font-medium text-gray-900 mb-6">Profile Information</h3>
                    <form onSubmit={handleSubmitProfile(onSubmitProfile)} className="space-y-6">
                        <div className="grid grid-cols-1 md:grid-cols-2 gap-6">
                            <div>
                                <label className="label">Full Name</label>
                                <input
                                    {...registerProfile('name', { required: 'Name is required' })}
                                    type="text"
                                    className="input"
                                />
                                {profileErrors.name && (
                                    <p className="mt-1 text-sm text-red-600">{profileErrors.name.message}</p>
                                )}
                            </div>
                            <div>
                                <label className="label">Email Address</label>
                                <input
                                    {...registerProfile('email', {
                                        required: 'Email is required',
                                        pattern: {
                                            value: /^[A-Z0-9._%+-]+@[A-Z0-9.-]+\.[A-Z]{2,}$/i,
                                            message: 'Invalid email address'
                                        }
                                    })}
                                    type="email"
                                    className="input"
                                />
                                {profileErrors.email && (
                                    <p className="mt-1 text-sm text-red-600">{profileErrors.email.message}</p>
                                )}
                            </div>
                        </div>
                        <div className="flex justify-end">
                            <button
                                type="submit"
                                disabled={isLoading}
                                className="btn btn-primary"
                            >
                                {isLoading ? 'Updating...' : 'Update Profile'}
                            </button>
                        </div>
                    </form>
                </div>
            )}

            {/* Preferences Tab */}
            {activeTab === 'preferences' && (
                <div className="space-y-6">
                    <div className="card">
                        <h3 className="text-lg font-medium text-gray-900 mb-6">Job Preferences</h3>
                        <form onSubmit={handleSubmitPreferences(onSubmitPreferences)} className="space-y-6">
                            <div>
                                <label className="label">Job Types</label>
                                <div className="grid grid-cols-2 md:grid-cols-3 gap-2">
                                    {jobTypes.map((type) => (
                                        <label key={type} className="flex items-center">
                                            <input
                                                type="checkbox"
                                                value={type}
                                                {...registerPreferences('job_types')}
                                                className="h-4 w-4 text-blue-600 focus:ring-blue-500 border-gray-300 rounded"
                                            />
                                            <span className="ml-2 text-sm text-gray-700">{type}</span>
                                        </label>
                                    ))}
                                </div>
                            </div>

                            <div>
                                <label className="label">Preferred Locations</label>
                                <div className="flex flex-wrap gap-2 mb-2">
                                    {watch('locations').map((location, index) => (
                                        <span key={index} className="badge badge-primary flex items-center">
                                            {location}
                                            <button
                                                type="button"
                                                onClick={() => removeLocation(index)}
                                                className="ml-1 text-red-600 hover:text-red-800"
                                            >
                                                ×
                                            </button>
                                        </span>
                                    ))}
                                </div>
                                <div className="flex">
                                    <input
                                        type="text"
                                        placeholder="Add location"
                                        className="input flex-1"
                                        onKeyPress={(e) => {
                                            if (e.key === 'Enter') {
                                                e.preventDefault()
                                                addLocation((e.target as HTMLInputElement).value)
                                                    ; (e.target as HTMLInputElement).value = ''
                                            }
                                        }}
                                    />
                                </div>
                            </div>

                            <div className="grid grid-cols-1 md:grid-cols-2 gap-6">
                                <div>
                                    <label className="label">Minimum Salary</label>
                                    <div className="relative">
                                        <CurrencyDollarIcon className="absolute left-3 top-1/2 transform -translate-y-1/2 h-5 w-5 text-gray-400" />
                                        <input
                                            {...registerPreferences('salary_min', { valueAsNumber: true })}
                                            type="number"
                                            className="input pl-10"
                                            placeholder="0"
                                        />
                                    </div>
                                </div>
                                <div>
                                    <label className="label">Maximum Salary</label>
                                    <div className="relative">
                                        <CurrencyDollarIcon className="absolute left-3 top-1/2 transform -translate-y-1/2 h-5 w-5 text-gray-400" />
                                        <input
                                            {...registerPreferences('salary_max', { valueAsNumber: true })}
                                            type="number"
                                            className="input pl-10"
                                            placeholder="0"
                                        />
                                    </div>
                                </div>
                            </div>

                            <div>
                                <label className="label">Skills</label>
                                <div className="flex flex-wrap gap-2 mb-2">
                                    {watch('skills').map((skill, index) => (
                                        <span key={index} className="badge badge-secondary flex items-center">
                                            {skill}
                                            <button
                                                type="button"
                                                onClick={() => removeSkill(index)}
                                                className="ml-1 text-red-600 hover:text-red-800"
                                            >
                                                ×
                                            </button>
                                        </span>
                                    ))}
                                </div>
                                <div className="grid grid-cols-4 md:grid-cols-6 gap-2">
                                    {commonSkills.map((skill) => (
                                        <button
                                            key={skill}
                                            type="button"
                                            onClick={() => addSkill(skill)}
                                            className="text-xs px-2 py-1 border border-gray-300 rounded hover:bg-gray-50"
                                        >
                                            {skill}
                                        </button>
                                    ))}
                                </div>
                            </div>

                            <div className="space-y-4">
                                <label className="flex items-center">
                                    <input
                                        type="checkbox"
                                        {...registerPreferences('remote_only')}
                                        className="h-4 w-4 text-blue-600 focus:ring-blue-500 border-gray-300 rounded"
                                    />
                                    <span className="ml-2 text-sm text-gray-700">Remote work only</span>
                                </label>
                                <label className="flex items-center">
                                    <input
                                        type="checkbox"
                                        {...registerPreferences('auto_apply_enabled')}
                                        className="h-4 w-4 text-blue-600 focus:ring-blue-500 border-gray-300 rounded"
                                    />
                                    <span className="ml-2 text-sm text-gray-700">Enable auto-apply</span>
                                </label>
                            </div>

                            <div className="flex justify-end">
                                <button
                                    type="submit"
                                    disabled={isLoading}
                                    className="btn btn-primary"
                                >
                                    {isLoading ? 'Updating...' : 'Update Preferences'}
                                </button>
                            </div>
                        </form>
                    </div>
                </div>
            )}

            {/* Notifications Tab */}
            {activeTab === 'notifications' && (
                <div className="card">
                    <h3 className="text-lg font-medium text-gray-900 mb-6">Notification Settings</h3>
                    <form onSubmit={handleSubmitPreferences(onSubmitPreferences)} className="space-y-6">
                        <div className="space-y-4">
                            <label className="flex items-center">
                                <input
                                    type="checkbox"
                                    {...registerPreferences('email_notifications')}
                                    className="h-4 w-4 text-blue-600 focus:ring-blue-500 border-gray-300 rounded"
                                />
                                <span className="ml-2 text-sm text-gray-700">Email notifications</span>
                            </label>
                            <p className="text-sm text-gray-500 ml-6">
                                Receive email notifications for job matches, application updates, and other important updates.
                            </p>
                        </div>

                        <div className="flex justify-end">
                            <button
                                type="submit"
                                disabled={isLoading}
                                className="btn btn-primary"
                            >
                                {isLoading ? 'Updating...' : 'Update Settings'}
                            </button>
                        </div>
                    </form>
                </div>
            )}
        </div>
    )
}
