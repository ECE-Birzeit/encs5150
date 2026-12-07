// https://vitepress.dev/guide/custom-theme
import { h } from 'vue'
import type { Theme } from 'vitepress'
import DefaultTheme from 'vitepress/theme'
import './custom.css'

import RegisterSW from './components/RegisterSW.vue'
import JumpToProcedure from './components/JumpToProcedure.vue'
import ContinueReading from './components/ContinueReading.vue'
import ExperimentIndex from './components/ExperimentIndex.vue'

import SiteFooter from './components/SiteFooter.vue'
import HomeSections from './components/HomeSections.vue'
import { data as counts } from './counts.data'

// The home page's section strip (counts from the pages) and the footer (home page only)
const sections = [
  { title: 'Experiments', meta: `${counts.experiments} experiments`, text: 'Layouts, Intents, SQLite, animation, preferences, fragments, REST APIs and Spring Boot.', href: '/experiments/' },
  { title: 'Setup', meta: 'Android Studio', text: 'Install Android Studio, create an emulator and set up a lab project.', href: '/setup/' },
  { title: 'Lab manual', meta: 'PDF', text: "The department's full manual, to print or read offline.", href: '/ENCS515-Manual-2025.pdf', ext: true },
]
const footer = {
  code: 'ENCS5150',
  name: 'Advanced Computer Systems Engineering Laboratory',
  repo: 'ECE-Birzeit/encs5150',
  columns: [
    { title: 'Course', links: [
      { text: 'Experiments', href: '/experiments/' },
      { text: 'Setup guide', href: '/setup/' },
    ] },
    { title: 'Downloads', links: [
      { text: 'Lab manual (PDF)', href: '/ENCS515-Manual-2025.pdf', ext: true },
      { text: 'Android Studio', href: 'https://developer.android.com/studio', ext: true },
      { text: 'IntelliJ IDEA', href: 'https://www.jetbrains.com/idea/download/', ext: true },
    ] },
    { title: 'Project', links: [
      { text: 'All ECE labs', href: 'https://birzeit.me/', ext: true },
      { text: 'Source on GitHub', href: 'https://github.com/ECE-Birzeit/encs5150', ext: true },
      { text: 'Report a problem', href: 'https://github.com/ECE-Birzeit/encs5150/issues', ext: true },
    ] },
  ],
}

export default {
  extends: DefaultTheme,
  Layout() {
    return h(DefaultTheme.Layout, null, {
      'home-hero-actions-after': () => h(ContinueReading, { lab: 'encs5150', mode: 'card' }),
      'home-features-after': () => h(HomeSections, { items: sections }),
      'doc-before': () => h(JumpToProcedure),
      'layout-bottom': () => [h(RegisterSW), h(ContinueReading, { lab: 'encs5150', mode: 'track' }), h(SiteFooter, footer)],
    })
  },
  enhanceApp({ app }) {
    app.component('ExperimentIndex', ExperimentIndex)
  },
} satisfies Theme
