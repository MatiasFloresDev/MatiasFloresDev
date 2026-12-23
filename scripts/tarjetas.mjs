/* Tarjetas de proyecto del perfil: portada arriba, letrero y descripción abajo.
   Necesita Playwright y Chrome:  node scripts/tarjetas.mjs  ->  img/t-<id>-dia.webp y -noche.webp
   Con PLAYWRIGHT_DESDE=<package.json> usa el Playwright de otro proyecto. */
import { createRequire } from 'node:module';
import { readFileSync, writeFileSync } from 'node:fs';
import { pathToFileURL, fileURLToPath } from 'node:url';
const req = createRequire(process.env.PLAYWRIGHT_DESDE ?? import.meta.url);
const { chromium } = req('playwright');
const aqui = new URL('./', import.meta.url);
const b64 = (f, t) => `data:${t};base64,${readFileSync(new URL(f, aqui)).toString('base64')}`;
const logo = (n) => readFileSync(new URL(`logos/${n}.svg`, aqui), 'utf8').replace(/<title>.*?<\/title>/, '').replace('<svg', '<svg fill="currentColor"');

const API = `<pre><i>@RestController</i>
<i>@RequestMapping</i>(<b>"/api/reports"</b>)
<u>public class</u> ReporteController {

  <i>@GetMapping</i>(<b>"/mis-reportes"</b>)
  <i>@PreAuthorize</i>(<b>"hasAnyRole('ADMIN',
    'REPORTANTE', 'TECNICO')"</b>)
  <u>public</u> ResponseEntity&lt;List&lt;ReporteDTOList&gt;&gt;
    misReportes(Authentication authentication) {</pre>`;

/* id, letrero, fondo, letra, texto, logos, portada */
const T = [
  ['filo', 'FILO', '#171B2E', '#FFC21A', 'Barberías: el cliente reserva solo y recibe su recordatorio.', ['nodedotjs', 'sqlite']],
  ['cartaviva', 'CARTA VIVA', '#E5267F', '#fff', 'Restaurantes: carta con QR, platos en 3D y pedidos a cocina.', ['nodedotjs', 'postgresql']],
  ['vuelto', 'VUELTO', '#FFC21A', '#B0154F', 'Bodegas: caja con fiado y cierre del día, funciona sin internet.', ['nodedotjs', 'postgresql']],
  ['huella', 'HUELLA', '#0E8A55', '#fff', 'Veterinarias: fichas, citas en línea y aviso de vacunas.', ['nodedotjs', 'postgresql']],
  ['canchita', 'CANCHITA', '#12A667', '#fff', 'Losas deportivas: reservas con adelanto por Yape.', ['nodedotjs', 'postgresql']],
  ['nivel', 'NIVEL', '#171B2E', '#4FE0FF', 'Tienda de videojuegos: catálogo y pedido por WhatsApp.', ['react', 'typescript', 'tailwindcss']],
  ['atiende', 'ATIENDE', '#B4235F', '#fff', 'Asistente de WhatsApp con IA que agenda citas y toma pedidos.', ['claude', 'whatsapp', 'nodedotjs']],
  ['cuadra', 'CUADRA', '#0B7A53', '#fff', 'Cruza tres Excel y muestra en qué fila está cada error.', ['python', 'pandas']],
  ['vigia', 'VIGÍA', '#0E6A86', '#fff', 'Prueba una web con un navegador real y avisa si algo se rompe.', ['javascript', 'cloudflare']],
  ['emite', 'EMITE', '#2547D0', '#fff', 'Boletas y facturas electrónicas escribiendo o dictando.', ['nodedotjs', 'postgresql']],
  ['despacho', 'DESPACHO', '#0A6ED1', '#fff', 'Pedidos y stock para distribuidoras, con SAP CAP y Fiori.', ['sap', 'javascript']],
  ['solicitud', 'SOLICITUD CLARA', '#2F5D8C', '#fff', 'Portal de solicitudes y análisis de requisitos.', ['react', 'typescript', 'springboot']],
  ['fixcampus', 'FIXCAMPUS WEB', '#166534', '#fff', 'Reporte de incidencias en un campus. Proyecto en equipo.', ['angular', 'typescript']],
  ['fixcampus-api', 'FIXCAMPUS API', '#4A862A', '#fff', 'La API del mismo proyecto: roles, seguridad y reportes.', ['springboot', 'openjdk', 'postgresql'], API],
];

const html = (noche) => `<style>
@font-face{font-family:Bungee;src:url(${b64('fuentes/bungee.ttf', 'font/ttf')})}
@font-face{font-family:Familjen;font-weight:400 700;src:url(${b64('fuentes/familjen.ttf', 'font/ttf')})}
body{margin:0;padding:20px;background:transparent;font-family:Familjen}
.t{position:relative;width:408px;height:318px;margin-bottom:20px;box-sizing:border-box;border-radius:16px;overflow:hidden;background:${noche ? '#1A1734' : '#FFFFFF'};border:1px solid ${noche ? '#3A3268' : '#D3D9E0'};color:${noche ? '#F1ECFA' : '#1D1A2E'}}
.p{height:214px;overflow:hidden;background:#12102E}.p img{width:100%;display:block}
.l{position:absolute;left:16px;top:192px;padding:7px 14px 8px;border-radius:7px;font:25px/1 Bungee;box-shadow:0 0 0 4px ${noche ? '#1A1734' : '#FFFFFF'}}
.d{position:absolute;left:18px;right:112px;top:245px;font-size:18px;line-height:1.22;font-weight:500}
.i{position:absolute;right:16px;bottom:16px;display:flex;gap:8px;color:${noche ? '#B9AEDD' : '#5A6474'}}.i svg{width:23px;height:23px;display:block}
pre{margin:0;padding:18px 20px;font:13.500px/1.500 Consolas,monospace;color:#E8E3F6}pre i{font-style:normal;color:#FFC21A}pre b{font-weight:400;color:#7FD6A4}pre u{text-decoration:none;color:#FF7DB4}
</style>` + T.map(([id, n, f, c, d, l, extra]) => `<div class="t" id="${id}"><div class="p">${extra ?? `<img src="${b64(`portadas/${id}.webp`, 'image/webp')}">`}</div><div class="l" style="background:${f};color:${c}">${n}</div><div class="d">${d}</div><div class="i">${l.map(logo).join('')}</div></div>`).join('');

const nav = await chromium.launch({ channel: 'chrome' });
await Promise.all([false, true].map(async (noche) => {
  const pag = await nav.newPage({ viewport: { width: 460, height: 900 }, deviceScaleFactor: 2 });
  await pag.setContent(html(noche));
  await pag.evaluate(() => document.fonts.ready);
  for (const [id] of T) {
    const png = await pag.locator(`#${id}`).screenshot({ omitBackground: true });
    /* el propio Chrome convierte a webp */
    const w = await pag.evaluate(async (s) => { const i = new Image(); i.src = s; await i.decode(); const c = new OffscreenCanvas(i.width, i.height); c.getContext('2d').drawImage(i, 0, 0); const b = await c.convertToBlob({ type: 'image/webp', quality: .88 }); return btoa(Array.from(new Uint8Array(await b.arrayBuffer()), (x) => String.fromCharCode(x)).join('')); }, 'data:image/png;base64,' + png.toString('base64'));
    writeFileSync(new URL(`../img/t-${id}-${noche ? 'noche' : 'dia'}.webp`, aqui), Buffer.from(w, 'base64'));
  }
  console.log(noche ? 'noche' : 'dia', T.length, 'tarjetas');
}));
await nav.close();
