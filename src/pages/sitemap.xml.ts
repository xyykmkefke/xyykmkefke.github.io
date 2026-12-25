import type { APIRoute } from 'astro';
import snapshot from '../data/snapshot.json';
import site from '../data/site.json';

// 静态 sitemap：英中首页 + browse/about + 每个项目详情页（双语）。构建时从快照生成（离线、确定性）。
// 每条 url 带 lastmod（= 快照采集日，站点内容变更的真实依据）与 xhtml:link 语言对偶。
export const GET: APIRoute = () => {
  const base = 'https://xyykmkefke.github.io';
  const projects = snapshot.repos.filter((r) => !site.exclude.includes(r.name));
  const lastmod = snapshot.collected_at;

  const pairs: Array<{ en: string; zh: string }> = [
    { en: '/', zh: '/zh/' },
    { en: '/browse/', zh: '/zh/browse/' },
    { en: '/about/', zh: '/zh/about/' },
    ...projects.map((r) => ({ en: `/p/${r.name}/`, zh: `/zh/p/${r.name}/` })),
  ];

  const entry = ({ en, zh }: { en: string; zh: string }) => [
    '  <url>',
    `    <loc>${base}${en}</loc>`,
    `    <lastmod>${lastmod}</lastmod>`,
    `    <xhtml:link rel="alternate" hreflang="en" href="${base}${en}" />`,
    `    <xhtml:link rel="alternate" hreflang="zh-CN" href="${base}${zh}" />`,
    `    <xhtml:link rel="alternate" hreflang="x-default" href="${base}${en}" />`,
    '  </url>',
    '  <url>',
    `    <loc>${base}${zh}</loc>`,
    `    <lastmod>${lastmod}</lastmod>`,
    `    <xhtml:link rel="alternate" hreflang="en" href="${base}${en}" />`,
    `    <xhtml:link rel="alternate" hreflang="zh-CN" href="${base}${zh}" />`,
    `    <xhtml:link rel="alternate" hreflang="x-default" href="${base}${en}" />`,
    '  </url>',
  ];

  const body = [
    '<?xml version="1.0" encoding="UTF-8"?>',
    '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" xmlns:xhtml="http://www.w3.org/1999/xhtml">',
    ...pairs.flatMap(entry),
    '</urlset>',
    '',
  ].join('\n');

  return new Response(body, { headers: { 'Content-Type': 'application/xml; charset=utf-8' } });
};
