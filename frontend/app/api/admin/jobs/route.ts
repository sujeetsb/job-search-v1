import { NextRequest, NextResponse } from 'next/server'
import { getServerSession } from 'next-auth'
import { authOptions } from '../../auth/[...nextauth]/authOptions'

// Mock data - replace with actual database calls
const mockJobs = [
    {
        id: '1',
        title: 'Senior Frontend Developer',
        company: 'Tech Corp',
        location: 'San Francisco, CA',
        type: 'Full-time',
        salary: '$120k - $160k',
        status: 'active',
        createdAt: '2024-01-15',
        applicationsCount: 12
    },
    {
        id: '2',
        title: 'Product Manager',
        company: 'Innovation Labs',
        location: 'New York, NY',
        type: 'Full-time',
        salary: '$130k - $180k',
        status: 'active',
        createdAt: '2024-01-14',
        applicationsCount: 8
    },
    {
        id: '3',
        title: 'UX Designer',
        company: 'Design Studio',
        location: 'Remote',
        type: 'Contract',
        salary: '$80k - $100k',
        status: 'inactive',
        createdAt: '2024-01-13',
        applicationsCount: 5
    },
    {
        id: '4',
        title: 'Backend Engineer',
        company: 'Data Systems Inc',
        location: 'Austin, TX',
        type: 'Full-time',
        salary: '$110k - $150k',
        status: 'active',
        createdAt: '2024-01-12',
        applicationsCount: 15
    }
]

// GET /api/admin/jobs
export async function GET(request: NextRequest) {
    try {
        const session = await getServerSession(authOptions)
        
        if (!session || session.user.role !== 'admin') {
            return NextResponse.json({ error: 'Unauthorized' }, { status: 401 })
        }

        const { searchParams } = new URL(request.url)
        const search = searchParams.get('search') || ''
        const status = searchParams.get('status') || 'all'
        const type = searchParams.get('type') || 'all'

        // Filter jobs based on search criteria
        let filteredJobs = mockJobs

        if (search) {
            filteredJobs = filteredJobs.filter(job =>
                job.title.toLowerCase().includes(search.toLowerCase()) ||
                job.company.toLowerCase().includes(search.toLowerCase()) ||
                job.location.toLowerCase().includes(search.toLowerCase())
            )
        }

        if (status !== 'all') {
            filteredJobs = filteredJobs.filter(job => job.status === status)
        }

        if (type !== 'all') {
            filteredJobs = filteredJobs.filter(job => job.type === type)
        }

        return NextResponse.json({
            jobs: filteredJobs,
            total: filteredJobs.length
        })
    } catch (error) {
        console.error('Error fetching jobs:', error)
        return NextResponse.json({ error: 'Internal server error' }, { status: 500 })
    }
}

// PUT /api/admin/jobs/:id
export async function PUT(
    request: NextRequest,
    { params }: { params: { id: string } }
) {
    try {
        const session = await getServerSession(authOptions)
        
        if (!session || session.user.role !== 'admin') {
            return NextResponse.json({ error: 'Unauthorized' }, { status: 401 })
        }

        const { title, company, location, type, salary, status } = await request.json()

        // Mock implementation - replace with actual database update
        const jobIndex = mockJobs.findIndex(job => job.id === params.id)
        if (jobIndex === -1) {
            return NextResponse.json({ error: 'Job not found' }, { status: 404 })
        }

        mockJobs[jobIndex] = {
            ...mockJobs[jobIndex],
            title: title || mockJobs[jobIndex].title,
            company: company || mockJobs[jobIndex].company,
            location: location || mockJobs[jobIndex].location,
            type: type || mockJobs[jobIndex].type,
            salary: salary || mockJobs[jobIndex].salary,
            status: status || mockJobs[jobIndex].status
        }

        return NextResponse.json({ job: mockJobs[jobIndex] })
    } catch (error) {
        console.error('Error updating job:', error)
        return NextResponse.json({ error: 'Internal server error' }, { status: 500 })
    }
}

// DELETE /api/admin/jobs/:id
export async function DELETE(
    request: NextRequest,
    { params }: { params: { id: string } }
) {
    try {
        const session = await getServerSession(authOptions)
        
        if (!session || session.user.role !== 'admin') {
            return NextResponse.json({ error: 'Unauthorized' }, { status: 401 })
        }

        // Mock implementation - replace with actual database deletion
        const jobIndex = mockJobs.findIndex(job => job.id === params.id)
        if (jobIndex === -1) {
            return NextResponse.json({ error: 'Job not found' }, { status: 404 })
        }

        // Remove job from mock array
        mockJobs.splice(jobIndex, 1)

        return NextResponse.json({ message: 'Job deleted successfully' })
    } catch (error) {
        console.error('Error deleting job:', error)
        return NextResponse.json({ error: 'Internal server error' }, { status: 500 })
    }
}