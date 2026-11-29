from django.urls import Resolver404, resolve, reverse
from juntagrico.tests import JuntagricoTestCase


class MagTests(JuntagricoTestCase):
    def test_template_override(self):
        self.assertGet(reverse('home'), member=self.admin)
        self.assertGet(reverse('jobs'), member=self.admin)

    def test_stats(self):
        self.assertGet(reverse('mag-stats'), 302, self.member2)
        self.assertGet(reverse('mag-stats'), member=self.admin)
        self.assertGet(reverse('mag-stats-export'), 302, self.member2)
        self.assertGet(reverse('mag-stats-export'), member=self.admin)

    def test_api(self):
        self.assertGet(reverse('mag-mailing-list'), 302, self.member2)
        self.assertGet(reverse('mag-mailing-list'), member=self.admin)
        self.assertGet(reverse('mag-contact-list'), 302, self.member2)
        self.assertGet(reverse('mag-contact-list'), member=self.admin)

    def test_memberlist(self):
        self.assertGet(reverse('mag-mailing-list'), 302, self.member2)
        self.assertGet(reverse('mag-mailing-list'), member=self.admin)
        self.assertGet(reverse('mag-contact-list'), 302, self.member2)
        self.assertGet(reverse('mag-contact-list'), member=self.admin)

    def test_subscription_export(self):
        self.assertGet(reverse('export-subscriptions-mag'), 302, self.member2)
        self.assertGet(reverse('export-subscriptions-mag'), member=self.admin)

    def test_job_admin(self):
        self.assertGet(reverse('admin:action-mass-copy-job', args=[self.job1.id]), member=self.admin)

    def test_oauth_management_and_oidc_routes_are_not_exposed(self):
        unavailable_urls = [
            '/o/applications/',
            '/o/applications/register/',
            '/o/applications/not-an-app/',
            '/o/applications/not-an-app/update/',
            '/o/applications/not-an-app/delete/',
            '/o/authorized_tokens/',
            '/o/authorized_tokens/not-a-token/delete/',
            '/o/.well-known/openid-configuration',
            '/o/.well-known/jwks.json',
            '/o/userinfo/',
            '/o/logout/',
        ]
        for url in unavailable_urls:
            with self.assertRaises(Resolver404):
                resolve(url)

        self.assertGet(reverse('oauth2_provider:authorize'), 400, self.member2)
