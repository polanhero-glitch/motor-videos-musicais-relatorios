// Decodificador PNG mínimo (8-bit, color types 0/2/6, sem entrelaçamento) via zlib do Node.
import { inflateSync } from 'node:zlib';

export function decodePng(buf) {
  if (buf.readUInt32BE(0) !== 0x89504e47) throw new Error('não é PNG');
  let off = 8, width, height, bitDepth, colorType, interlace;
  const idat = [];
  while (off < buf.length) {
    const len = buf.readUInt32BE(off);
    const type = buf.toString('ascii', off + 4, off + 8);
    const data = buf.subarray(off + 8, off + 8 + len);
    if (type === 'IHDR') {
      width = data.readUInt32BE(0); height = data.readUInt32BE(4);
      bitDepth = data[8]; colorType = data[9]; interlace = data[12];
    } else if (type === 'IDAT') idat.push(data);
    else if (type === 'IEND') break;
    off += 12 + len;
  }
  if (bitDepth !== 8 || interlace !== 0 || ![0, 2, 6].includes(colorType))
    throw new Error(`PNG não suportado: bitDepth=${bitDepth} colorType=${colorType} interlace=${interlace}`);
  const ch = colorType === 6 ? 4 : colorType === 2 ? 3 : 1;
  const raw = inflateSync(Buffer.concat(idat));
  const stride = width * ch;
  const out = Buffer.alloc(stride * height);
  for (let y = 0; y < height; y++) {
    const filter = raw[y * (stride + 1)];
    const row = raw.subarray(y * (stride + 1) + 1, (y + 1) * (stride + 1));
    const prev = y > 0 ? out.subarray((y - 1) * stride, y * stride) : null;
    const cur = out.subarray(y * stride, (y + 1) * stride);
    for (let x = 0; x < stride; x++) {
      const a = x >= ch ? cur[x - ch] : 0;
      const b = prev ? prev[x] : 0;
      const c = prev && x >= ch ? prev[x - ch] : 0;
      let v = row[x];
      if (filter === 1) v = (v + a) & 255;
      else if (filter === 2) v = (v + b) & 255;
      else if (filter === 3) v = (v + ((a + b) >> 1)) & 255;
      else if (filter === 4) {
        const p = a + b - c, pa = Math.abs(p - a), pb = Math.abs(p - b), pc = Math.abs(p - c);
        v = (v + (pa <= pb && pa <= pc ? a : pb <= pc ? b : c)) & 255;
      } else if (filter !== 0) throw new Error('filtro PNG ' + filter);
      cur[x] = v;
    }
  }
  // normaliza para RGBA
  let rgba;
  if (ch === 4) rgba = out;
  else {
    rgba = Buffer.alloc(width * height * 4);
    for (let i = 0; i < width * height; i++) {
      if (ch === 3) { rgba[i*4] = out[i*3]; rgba[i*4+1] = out[i*3+1]; rgba[i*4+2] = out[i*3+2]; }
      else { rgba[i*4] = rgba[i*4+1] = rgba[i*4+2] = out[i]; }
      rgba[i*4+3] = 255;
    }
  }
  return { width, height, rgba };
}

export function pixel(img, x, y) {
  const i = (y * img.width + x) * 4;
  return [img.rgba[i], img.rgba[i+1], img.rgba[i+2], img.rgba[i+3]];
}

// estatísticas de diferença entre duas imagens RGBA do mesmo tamanho
export function diffStats(a, b) {
  if (a.width !== b.width || a.height !== b.height)
    return { sameSize: false, a: [a.width, a.height], b: [b.width, b.height] };
  let diffPixels = 0, maxDelta = 0, sumDelta = 0;
  const n = a.width * a.height;
  for (let i = 0; i < n; i++) {
    let d = 0;
    for (let c = 0; c < 3; c++) d = Math.max(d, Math.abs(a.rgba[i*4+c] - b.rgba[i*4+c]));
    if (d > 0) diffPixels++;
    if (d > maxDelta) maxDelta = d;
    sumDelta += d;
  }
  return { sameSize: true, pixels: n, diffPixels, diffPct: Math.round(diffPixels / n * 10000) / 100,
           maxChannelDelta: maxDelta, meanMaxDelta: Math.round(sumDelta / n * 1000) / 1000 };
}

// Marcador binário: 16 células de 60px, x0=60, y centro=1850. Célula0=sync(1),
// células1..8 = valor 8 bits MSB primeiro, célula9 = paridade par, 10..15 = 101010.
export function decodeMarker(img) {
  const bits = [];
  for (let i = 0; i < 16; i++) {
    const [r, g, b] = pixel(img, 60 + i * 60 + 30, 1850);
    bits.push((r + g + b) / 3 > 127 ? 1 : 0);
  }
  let value = 0;
  for (let i = 1; i <= 8; i++) value = (value << 1) | bits[i];
  let parity = 0;
  for (let i = 1; i <= 9; i++) parity ^= bits[i];
  const tailOk = bits.slice(10).join('') === '101010';
  return { bits: bits.join(''), value, syncOk: bits[0] === 1, parityOk: parity === 0, tailOk,
           ok: bits[0] === 1 && parity === 0 && tailOk };
}
