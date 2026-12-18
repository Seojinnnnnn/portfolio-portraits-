import { createServer } from 'node:http';
import { readFile } from 'node:fs/promises';
import { fileURLToPath } from 'node:url';
import { resolve, sep, extname } from 'node:path';

const root = fileURLToPath(new URL('.', import.meta.url));
const context = await readFile(new URL('./workflow.md', import.meta.url), 'utf8');
const key = process.env.OPENAI_API_KEY;
const limits = new Map();
const types = {'.html':'text/html; charset=utf-8','.png':'image/png','.jpg':'image/jpeg','.webp':'image/webp','.svg':'image/svg+xml','.json':'application/json'};
const json = (res, status, data) => {
  res.writeHead(status, {'Content-Type':'application/json; charset=utf-8'});
  res.end(JSON.stringify(data));
};
const minute = setInterval(() => limits.clear(), 60000);
minute.unref();

createServer(async (req, res) => {
  try {
    const path = new URL(req.url, 'http://localhost').pathname;
    if (req.method === 'POST' && path === '/api/question') {
      if (!key) return json(res, 503, {error:'AI 서버 설정이 필요해요.'});
      const ip = req.socket.remoteAddress;
      const count = limits.get(ip) ?? 0;
      if (count >= 30) return json(res, 429, {error:'질문이 몰리고 있어요. 잠시 후 다시 시도해 주세요.'});
      limits.set(ip, count + 1);
      let body = '';
      for await (const chunk of req) {
        body += chunk;
        if (body.length > 4096) return json(res, 413, {error:'질문을 조금 줄여 주세요.'});
      }
      let question;
      try { ({question} = JSON.parse(body)); }
      catch { return json(res, 400, {error:'질문을 다시 입력해 주세요.'}); }
      if (typeof question !== 'string' || !question.trim() || question.length > 500) {
        return json(res, 400, {error:'500자 이내로 질문을 입력해 주세요.'});
      }
      const response = await fetch('https://api.openai.com/v1/chat/completions', {
        method:'POST',
        headers:{Authorization:'Bearer ' + key,'Content-Type':'application/json'},
        signal:AbortSignal.timeout(25000),
        body:JSON.stringify({
          model:process.env.OPENAI_MODEL || 'gpt-4.1-mini',
          max_completion_tokens:450,
          messages:[
            {role:'system',content:'Portfolio Portraits 발표 도우미다. 아래 프로젝트 기록에 근거해 한국어 2~4문장으로 답하라. 기록에 없는 수치, 발견, 개인 동기나 최종 디자인은 추측하지 말고 확인되지 않았다고 말하라. 프로젝트와 무관한 질문은 주제를 안내하라.\n\n' + context},
            {role:'user',content:question.trim()}
          ]
        })
      });
      if (!response.ok) return json(res, 502, {error:'AI 답변을 가져오지 못했어요. 잠시 후 다시 시도해 주세요.'});
      const data = await response.json();
      const answer = data.choices?.[0]?.message?.content?.trim();
      return answer ? json(res, 200, {answer}) : json(res, 502, {error:'응답이 비어 있어요. 다시 시도해 주세요.'});
    }
    const relative = path === '/' ? 'space.html' : decodeURIComponent(path.slice(1));
    const filename = resolve(root, relative);
    const allowed = ['index.html','space.html','experiment.html','sizes.html'].includes(relative)
      || /^(assets|fullpage)\//.test(relative);
    if (req.method !== 'GET' || !allowed || !filename.startsWith(resolve(root) + sep) || !types[extname(filename)]) {
      return json(res, 404, {error:'페이지를 찾을 수 없어요.'});
    }
    const data = await readFile(filename);
    res.writeHead(200, {'Content-Type':types[extname(filename)]});
    res.end(data);
  } catch (error) {
    if (error.code === 'ENOENT') return json(res, 404, {error:'페이지를 찾을 수 없어요.'});
    json(res, 502, {error:'요청을 처리하지 못했어요. 잠시 후 다시 시도해 주세요.'});
  }
}).listen(Number(process.env.PORT || 3000));
