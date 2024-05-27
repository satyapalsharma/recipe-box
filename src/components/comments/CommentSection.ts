import React from 'react';
import type { Comment } from '../../types/comment';

export interface CommentSectionProps { comments: Comment[]; onSubmit: (content: string) => void; }
export function CommentSection({ comments, onSubmit }: CommentSectionProps): React.ReactElement {
  return React.createElement('section', undefined, React.createElement('h3', undefined, 'Comments'), comments.map((comment) => React.createElement('p', { key: comment.id }, comment.content)), React.createElement('button', { onClick: () => onSubmit('') }, 'Add comment'));
}
