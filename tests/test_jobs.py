from bridge.jobs import stage,decide
def test_reject_job():
 job=stage('command',{'command':'pwd'}); assert decide(job['id'],False)['status']=='rejected'
def test_disallowed_command_fails():
 job=stage('command',{'command':'rm -rf workspace'}); assert decide(job['id'],True)['status']=='failed'
