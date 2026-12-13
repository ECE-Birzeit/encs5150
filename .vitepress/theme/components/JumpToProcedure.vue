<script setup lang="ts">
// Buttons at the top of an experiment page: "Jump to the procedure" (the first section after
// Background: Examples, Configuration Steps, ...), "Lab manual (PDF)": the page's own `manual:`
// link (its chapter) or, failing that, the lab's whole manual (themeConfig.lab.manual, set by
// lab-template's config), and "Slides (PDF)" when the page sets `slides:`. Same component on
// every lab site. Any page may also set `document:` (a file to download) and `documentLabel:`
// (its button text), as the project pages do for the project brief.
import { computed, nextTick, onMounted, ref, watch } from 'vue'
import { useData, useRoute, withBase } from 'vitepress'

const route = useRoute()
const { frontmatter, theme } = useData()
const target = ref<{ id: string } | null>(null)
const IDS = ['procedure', 'examples', 'example', 'lab-work', 'tasks']
const isExperiment = computed(() => /\/experiments\/exp\d+-/.test(route.path))
const slides = computed(() => (isExperiment.value && frontmatter.value.slides ? withBase(frontmatter.value.slides) : ''))
const document_ = computed(() => (frontmatter.value.document ? withBase(frontmatter.value.document) : ''))
const documentLabel = computed(() => frontmatter.value.documentLabel || 'Document')
const manual = computed(() => {
  const link = frontmatter.value.manual || theme.value.lab?.manual
  return isExperiment.value && link ? withBase(link) : ''
})

function find() {
  target.value = null
  if (!isExperiment.value) return
  const h2s = Array.from(document.querySelectorAll<HTMLElement>('.vp-doc h2[id]'))
  const bg = h2s.findIndex((h) => h.id === 'background')
  if (bg !== -1 && h2s[bg + 1]) { target.value = { id: h2s[bg + 1].id }; return }
  for (const id of IDS) {
    const h = h2s.find((x) => x.id === id || x.id.startsWith(id + '-'))
    if (h) { target.value = { id: h.id }; return }
  }
}
onMounted(find)
watch(() => route.path, () => nextTick(find))

function go(e: MouseEvent) {
  const h = target.value && document.getElementById(target.value.id)
  if (!h) return
  e.preventDefault()
  history.pushState(null, '', '#' + target.value!.id)
  h.scrollIntoView({ behavior: matchMedia('(prefers-reduced-motion: reduce)').matches ? 'auto' : 'smooth', block: 'start' })
}
</script>

<template>
  <div v-if="target || manual || slides || document_" class="jump-row">
    <a v-if="document_" class="jump alt dl" :href="document_" download>{{ documentLabel }} <svg class="icon" viewBox="0 0 16 16" width="14" height="14" aria-hidden="true"><path d="M8 3v8M4.5 7.5 8 11l3.5-3.5M3.5 13h9" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round"/></svg></a>
    <a v-if="slides" class="jump alt" :href="slides" target="_blank" rel="noopener">Slides (PDF) <svg class="icon" viewBox="0 0 16 16" width="14" height="14" aria-hidden="true"><path d="M5 11 11 5M6 5h5v5" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round"/></svg></a>
    <a v-if="manual" class="jump alt" :href="manual" target="_blank" rel="noopener">Lab manual (PDF) <svg class="icon" viewBox="0 0 16 16" width="14" height="14" aria-hidden="true"><path d="M5 11 11 5M6 5h5v5" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round"/></svg></a>
    <a v-if="target" class="jump" :href="'#' + target.id" @click="go">Jump to the procedure <svg class="icon" viewBox="0 0 16 16" width="14" height="14" aria-hidden="true"><path d="M8 3v10M4 9l4 4 4-4" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round"/></svg></a>
  </div>
</template>

<style scoped>
.jump-row { display: flex; flex-wrap: wrap; justify-content: flex-end; gap: 8px; margin-bottom: 8px }
.jump {
  display: inline-flex; align-items: center; gap: 8px; min-height: 36px; padding: 0 14px;
  border: 1px solid var(--vp-c-brand-1); border-radius: 18px; color: var(--vp-c-brand-1);
  font-size: 13.5px; font-weight: 600; text-decoration: none; transition: background .2s, color .2s, border-color .2s;
}
.jump:hover { background: var(--vp-c-brand-1); color: var(--vp-c-bg) }
.jump.alt { border-color: var(--vp-c-divider); color: var(--vp-c-text-2) }
.jump.alt:hover { border-color: var(--vp-c-text-1); background: transparent; color: var(--vp-c-text-1) }
.jump .icon { flex: none; transition: transform .3s }
.jump:hover .icon { transform: translateY(2px) }
.jump.alt:hover .icon { transform: translate(1px, -1px) }
.jump.alt.dl:hover .icon { transform: translateY(2px) }
.jump.alt:hover span { transform: translate(2px, -2px) }
@media (prefers-reduced-motion: reduce) { .jump span { transition: none } }
</style>
