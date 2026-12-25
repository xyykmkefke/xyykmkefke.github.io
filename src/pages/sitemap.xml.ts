import type { APIRoute } from 'astro';
import snapshot from '../data/snapshot.json';
import site from '../data/site.json';

// 静态 sitemap：英中首页 + browse/about + 每个项目详情页（双语）。构建时从快照生成（离线、确定性）。
export const GET: APIRoute = () => {
  const base = 'https://xyykmkefke.github.io';
  const projects = snapshot.repos.filter((r) => !site.exclude.includes(r.name));
  const locs = [
    `${base}/`,
    `${base}/browse/`,
    `${base}/about/`,
    `${base}/zh/`,
    `${base}/zh/browse/`,
    `${base}/zh/about/`,
    ...projects.map((r) => `${base}/p/${r.name}/`),
    ...projects.map((r) => `${base}/zh/p/${r.name}/`),
  ];
  const body = [
    '<?xml version="1.0" encoding="UTF-8"?>',
    '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">',
    ...locs.map((l) => `  <url><loc>${l}</loc></url>`),
    '</urlset>',
    '',
  ].join('\n');
  return new Response(body, { headers: { 'Content-Type': 'application/xml; charset=utf-8' } });
};
