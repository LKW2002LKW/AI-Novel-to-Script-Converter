export interface User {
  id: string
  email: string
  username: string
  is_active: boolean
  created_at: string
}

export interface Project {
  id: string
  user_id: string
  title: string
  description: string | null
  genre: string | null
  status: 'draft' | 'processing' | 'completed' | 'failed'
  created_at: string
  updated_at: string
}

export interface Chapter {
  id: string
  project_id: string
  chapter_number: number
  title: string | null
  raw_text: string
  word_count: number
  created_at: string
}

export interface ConversionJob {
  id: string
  project_id: string
  celery_task_id: string | null
  status: 'pending' | 'running' | 'completed' | 'failed'
  progress: number
  error_message: string | null
  model_used: string
  prompt_tokens: number | null
  completion_tokens: number | null
  started_at: string | null
  completed_at: string | null
  created_at: string
}

export interface ScriptVersion {
  id: string
  job_id: string
  version_number: number
  yaml_content: string
  parsed_data: Record<string, unknown>
  is_current: boolean
  created_at: string
}

export interface ApiResponse<T> {
  success: boolean
  data: T
  meta: {
    request_id: string
    timestamp: string
  }
}

export interface ApiError {
  success: false
  error: {
    code: string
    message: string
    details?: Array<{ field: string; issue: string }>
  }
}
