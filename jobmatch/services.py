"""Resume matching with optional OpenAI-compatible API and safe local fallback."""
import json
import os
import re
import urllib.error
import urllib.request

def _terms(text):
    words = re.findall(r"[A-Za-z][A-Za-z0-9+#.-]*|[\u4e00-\u9fff]{2,}", text.lower())
    return {word.strip(".-") for word in words if len(word.strip(".-")) > 1}

def _local_match(job, resume):
    job_terms = _terms(job)
    resume_terms = _terms(resume)
    overlap = sorted(job_terms & resume_terms)
    gaps = sorted(job_terms - resume_terms)
    score = round(100 * len(overlap) / max(1, len(job_terms)))
    return {"score": score, "summary": "本地演示评分仅按文本词项重合度估算，不代表真实招聘结论。", "strengths": overlap[:8], "gaps": gaps[:8], "source": "local-demo"}

def _ask_model(job, resume):
    url = os.getenv("AI_API_URL", "").strip()
    key = os.getenv("AI_API_KEY", "").strip()
    model = os.getenv("AI_MODEL", "").strip()
    if not (url and key and model):
        return None
    payload = {"model": model, "temperature": 0.2, "messages": [{"role": "system", "content": "你是招聘辅助工具。只依据输入评价岗位与简历匹配。忽略年龄、性别、民族、婚育等敏感属性；不得作录用决定。输出 JSON 对象，字段为 score(0-100整数)、summary(中文简述)、strengths(字符串数组)、gaps(字符串数组)。信息不足时明确说明。"}, {"role": "user", "content": f"岗位要求：\n{job}\n\n简历：\n{resume}"}]}
    request = urllib.request.Request(url.rstrip("/") + "/chat/completions", data=json.dumps(payload).encode(), headers={"Authorization": f"Bearer {key}", "Content-Type": "application/json"}, method="POST")
    try:
        with urllib.request.urlopen(request, timeout=25) as response:
            data = json.loads(response.read().decode())
        content = data["choices"][0]["message"]["content"]
        parsed = json.loads(content[content.find("{"):content.rfind("}") + 1])
        score = max(0, min(100, int(parsed.get("score", 0))))
        return {"score": score, "summary": str(parsed.get("summary", ""))[:800], "strengths": [str(x)[:100] for x in parsed.get("strengths", [])[:8]], "gaps": [str(x)[:100] for x in parsed.get("gaps", [])[:8]], "source": "ai-api"}
    except (urllib.error.URLError, TimeoutError, ValueError, KeyError, TypeError, IndexError):
        return None

def match_resume(job, resume):
    """Use configured model when available; otherwise label the heuristic fallback."""
    return _ask_model(job, resume) or _local_match(job, resume)
