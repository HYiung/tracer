import random
from django.shortcuts import render, HttpResponse
from tracer.local_settings import MY_PHONE, TENCENT_SMS_TEMPLATE
from web.forms.account import RegisterModelForm
from utils.tencent.sms import send_sms_single


# Create your views here.
def send_sms(request):
    '''
    发送短信
    :param request:
    :return:
    '''
    tpl = request.GET.get('tpl')
    template_id = TENCENT_SMS_TEMPLATE.get(tpl)
    if not template_id:
        return HttpResponse('模板不存在')
    code = random.randrange(1000, 9999)
    res = send_sms_single(MY_PHONE, template_id, [code, ])
    if res['result'] == 0:
        return HttpResponse('成功')
    else:
        return HttpResponse(res['errmsg'])


def register(request):
    form = RegisterModelForm()
    return render(request, 'app01/register.html', {'form': form})
