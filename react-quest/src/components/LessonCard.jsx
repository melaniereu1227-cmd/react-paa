export default function LessonCard({ title, topic, type, level, content }) {
  return (
    <article className="rounded-3xl border border-white/10 bg-slate-900/70 p-6">
      <div className="mb-4 flex gap-2">
        <span>{topic}</span>
        <span>{type}</span>
        <span>{level}</span>
      </div>

      <h3 className="text-xl font-semibold text-white">{title}</h3>

      <p className="mt-3 text-slate-300">
        {content}
      </p>
    </article>
  )
}