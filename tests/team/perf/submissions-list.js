import http from 'k6/http';
import { check } from 'k6';
import { Rate } from 'k6/metrics';

const failures = new Rate('unexpected_failures');
const baseURL = (__ENV.BASE_URL || 'http://127.0.0.1:8000').replace(/\/$/, '');
const sessionCookie = __ENV.SESSION_COOKIE;
const vus = Number(__ENV.VUS || 1);
const duration = __ENV.DURATION || '60s';
const cookieName = __ENV.SESSION_COOKIE_NAME || 'sessionid';

if (!sessionCookie) {
  throw new Error('Set SESSION_COOKIE to an authenticated organiser session cookie; do not hard-code credentials.');
}
if (![1, 5].includes(vus)) {
  throw new Error('VUS must be 1 or 5 to match the documented acceptance workloads.');
}

export const options = {
  scenarios: {
    organiser_submission_list: {
      executor: 'ramping-vus',
      startVUs: 0,
      stages: [
        { duration: '10s', target: vus },
        { duration, target: vus },
      ],
      gracefulRampDown: '5s',
    },
  },
  thresholds: {
    http_req_duration: [`p(95)<${vus === 1 ? 1000 : 2000}`],
    unexpected_failures: ['rate<=0.01'],
  },
};

export default function () {
  const response = http.get(
    `${baseURL}/orga/event/sqe-conf/submissions/`,
    {
      headers: { Cookie: `${cookieName}=${sessionCookie}` },
      tags: { operation: 'organiser_submission_list' },
      redirects: 0,
    },
  );

  const ok = check(response, {
    'organiser submissions page returns HTTP 200': (r) => r.status === 200,
  });
  failures.add(!ok);
}
