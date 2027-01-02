"""Offline checks for GitHub activity and the printable résumé."""
import os
from pathlib import Path
from urllib.parse import parse_qs, urlsplit

from playwright.sync_api import sync_playwright, expect

HTML = Path(__file__).resolve().parents[1] / 'index.html'
OWNER = 'ahmadkhan-csbs'
USER = {'login': OWNER}
REPO = dict(name='Orbit', pushed_at='2026-12-30T00:00:00Z', owner=USER, size=100, fork=False, private=False, archived=False)
PR = dict(html_url=f'https://github.com/{OWNER}/Orbit/pull/1', number=1, user=USER,
          title='<img src=x> Fix map', pull_request={'merged_at': '2026-12-30T00:00:00Z'})


def check(browser, offline):
    page = browser.new_page(viewport={'width': 360, 'height': 800})
    errors = []
    page.on('pageerror', lambda error: errors.append(str(error)))

    def respond(route):
        url = urlsplit(route.request.url)
        if url.hostname == "cdn.tailwindcss.com":
            return route.fulfill(content_type="application/javascript", body="window.tailwind = {};")
        if url.hostname == 'portfolio.test':
            return route.fulfill(path=HTML)
        if url.hostname != 'api.github.com':
            return route.abort()
        if url.path.endswith('/repos'):
            assert parse_qs(url.query)['sort'] == ['pushed']
            if offline:
                return route.fulfill(status=403, json={})
            return route.fulfill(json=[dict(REPO, fork=True), dict(REPO, name=OWNER),
                                       dict(REPO, archived=True), dict(REPO, private=True), REPO])
        if url.path == '/search/issues':
            assert set(parse_qs(url.query)['q'][0].split()) == {
                'is:merged', 'is:pr', 'is:public', 'author:' + OWNER}
            return route.fulfill(json=dict(incomplete_results=offline, total_count=1,
                                           items=[dict(PR, html_url='javascript:alert(1)'), PR]))
        return route.fulfill(json=dict(public_repos=12, followers=0))

    page.route('**/*', respond)
    page.goto('https://portfolio.test/')
    expect(page.locator('#sync-status')).to_contain_text('unavailable' if offline else 'Updated')
    expect(page.locator('#gh-followers-count')).to_have_text('0')
    expect(page.locator('#live-repo-strip a')).to_have_count(2 if offline else 1)
    expect(page.locator('#gh-merged-count a')).to_have_text('GitHub' if offline else '1')
    expect(page.locator('#merged-list a')).to_have_count(1)
    if not offline:
        expect(page.locator('#merged-list a')).to_have_attribute('href', PR['html_url'])
        expect(page.locator('#merged-list')).to_contain_text(PR['title'])
        expect(page.locator('#merged-list img')).to_have_count(0)
    expect(page.locator('#github-stats a[href*="discussioncomment-"]')).to_have_count(3)
    page.evaluate('openResumeModal()')
    page.emulate_media(media='print')
    expect(page.locator('#github-stats')).to_be_hidden()
    expect(page.locator('#resume-printable-area')).to_be_visible()
    expect(page.locator('#resume-printable-area h1')).to_have_text('Ahmad Khan')
    assert not errors, errors
    page.close()


if __name__ == '__main__':
    with sync_playwright() as pw:
        chromium = pw.chromium.launch(executable_path=os.getenv('CHROMIUM_PATH'))
        for unavailable in [False, True]:
            check(chromium, unavailable)
        chromium.close()
    print('Activity, partial failures and print checks passed')
