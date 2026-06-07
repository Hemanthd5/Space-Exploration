import urllib.request, urllib.error
try:
    r = urllib.request.urlopen('http://127.0.0.1:5000')
    data = r.read().decode('utf-8', errors='ignore')
    print('STATUS', r.getcode())
    print(data[:2000])
except urllib.error.HTTPError as e:
    print('HTTPError', e.code)
    try:
        print(e.read().decode('utf-8', errors='ignore')[:4000])
    except Exception as ex:
        print('failed to read body', ex)
except Exception as e:
    print('Error', e)
