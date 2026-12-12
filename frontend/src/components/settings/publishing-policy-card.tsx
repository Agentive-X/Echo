'use client'

import { useEffect, useState } from 'react'
import { toast } from 'sonner'
import { api, type PublishingPolicy } from '@/lib/api'

type Channel = keyof PublishingPolicy['channels']

const CHANNELS: { key: Channel; label: string; help: string }[] = [
  { key: 'wordpress', label: 'WordPress', help: 'Allow publishing posts live. Saving as a WordPress draft is always allowed.' },
  { key: 'threads', label: 'Threads', help: 'Allow posting to Threads directly from Echo.' },
]

export function PublishingPolicyCard({ projectId }: { projectId: string }) {
  const [policy, setPolicy] = useState<PublishingPolicy | null>(null)
  const [saving, setSaving] = useState(false)

  useEffect(() => {
    api.publishing.getPolicy(projectId).then(setPolicy).catch(() => setPolicy(null))
  }, [projectId])

  const toggle = async (channel: (typeof CHANNELS)[number]) => {
    if (!policy) return
    setSaving(true)
    try {
      const updated = await api.publishing.updatePolicy(projectId, { [channel.key]: !policy.channels[channel.key] })
      setPolicy(updated)
      toast.success(`${channel.label} publishing ${updated.channels[channel.key] ? 'enabled' : 'disabled'}`)
    } catch (error) {
      toast.error(error instanceof Error ? error.message : 'Only project admins can change publishing settings')
    } finally {
      setSaving(false)
    }
  }

  return (
    <div className="rounded-xl border border-border bg-card p-5 space-y-4">
      <div>
        <h3 className="font-medium text-sm">Direct publishing</h3>
        <p className="text-xs text-muted-foreground mt-1">
          Echo hands you drafts by default. Turn on a channel only when you trust Echo to publish there without another review step.
        </p>
      </div>
      {policy === null ? (
        <p className="text-xs text-muted-foreground">Publishing settings could not be loaded.</p>
      ) : (
        <ul className="space-y-3">
          {CHANNELS.map((channel) => (
            <li key={channel.key} className="flex items-start justify-between gap-4">
              <div>
                <p className="text-sm">{channel.label}</p>
                <p className="text-xs text-muted-foreground">{channel.help}</p>
              </div>
              <button
                type="button"
                role="switch"
                aria-checked={policy.channels[channel.key]}
                aria-label={`Allow direct publishing to ${channel.label}`}
                disabled={saving}
                onClick={() => void toggle(channel)}
                className={`shrink-0 rounded-full px-3 py-1 text-xs border ${
                  policy.channels[channel.key] ? 'bg-primary text-primary-foreground border-primary' : 'border-border text-muted-foreground'
                }`}
              >
                {policy.channels[channel.key] ? 'On' : 'Off'}
              </button>
            </li>
          ))}
        </ul>
      )}
      {policy?.updatedAt && (
        <p className="text-[11px] text-muted-foreground">Last changed {new Date(policy.updatedAt).toLocaleString()}</p>
      )}
    </div>
  )
}
