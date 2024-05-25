import { Comment } from '@/types/comment';
import { CommentForm } from './CommentForm';

interface CommentSectionProps {
  comments: Comment[];
  onSubmit: (content: string) => void;
}

export function CommentSection({ comments, onSubmit }: CommentSectionProps) {
  return (
    <div className="mt-8">
      <h3 className="text-2xl font-bold text-gray-900 mb-4">Comments</h3>
      <CommentForm onSubmit={onSubmit} />
      <div className="mt-6 space-y-4">
        {comments.map((comment) => (
          <div key={comment.id} className="bg-gray-50 rounded-lg p-4">
            <div className="flex items-center gap-2 mb-2">
              <span className="font-medium text-gray-900">{comment.user.username}</span>
              <span className="text-sm text-gray-500">
                {new Date(comment.created_at).toLocaleDateString()}
              </span>
            </div>
            <p className="text-gray-700">{comment.content}</p>
          </div>
        ))}
      </div>
    </div>
  );
}
