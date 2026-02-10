import { createRouter, createWebHistory } from 'vue-router';
import HomeView from '../views/HomeView.vue';
import PredictView from '../views/PredictView.vue';

const routes = [
  {
    path: '/',
    name: 'Home',
    component: HomeView,
  },
  {
    path: '/predict',
    name: 'Predict',
    component: PredictView,
  },
  {
    path: '/analyze',
    name: 'Analyze',
    component: () => import('../views/AnalyzeView.vue'),
  },
  {
    path: '/about',
    name: 'About',
    component: () => import('../views/AboutView.vue'),
  },
];

const router = createRouter({
  history: createWebHistory(import.meta.env.BASE_URL),
  routes,
});

router.afterEach((to, from) => {
  // Scroll to top on route change
  window.scrollTo(0, 0);
});

export default router;
