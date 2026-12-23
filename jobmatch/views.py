from django.shortcuts import render
from .services import match_resume

def index(request):
    result = None
    values = {"job": "", "resume": ""}
    if request.method == "POST":
        values = {"job": request.POST.get("job", "")[:6000], "resume": request.POST.get("resume", "")[:12000]}
        if values["job"].strip() and values["resume"].strip():
            result = match_resume(values["job"], values["resume"])
        else:
            result = {"score": 0, "summary": "请同时填写岗位要求和简历内容。", "strengths": [], "gaps": [], "source": "input-check"}
    return render(request, "jobmatch/index.html", {"result": result, **values})
