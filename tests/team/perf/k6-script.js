import http from 'k6/http';
import { check, sleep } from 'k6';

/**
 * k6 Performance Load Test (T3.5)
 * Operation Under Test: Organiser Submissions List Endpoint
 * System: pretalx (sqe-conf event)
 * Workload: Ramp-up + 60s steady state measurement
 */

export const options = {
  scenarios: {
    steady_state_load: {
      executor: 'ramping-vus',
      startVUs: 1,
      stages: [
        { duration: '10s', target: __ENV.VUS ? parseInt(__ENV.VUS) : 1 }, // Ramp-up
        { duration: '60s', target: __ENV.VUS ? parseInt(__ENV.VUS) : 1 }, // Steady state (>= 60s)
        { duration: '5s', target: 0 },                                    // Ramp-down
      ],
    },
  },
  thresholds: {
    // p95 latency must be under target threshold
    http_req_duration: [__ENV.VUS === '5' ? 'p(95)<2000' : 'p(95)<1000'],
    // Unexpected failure rate must remain below 1%
    http_req_failed: ['rate<0.01'],
  },
};

const BASE_URL = __ENV.BASE_URL || 'http://127.0.0.1:8000';
const EVENT_SLUG = __ENV.EVENT_SLUG || 'sqe-conf';
const TOKEN = __ENV.PRETALX_ORGA_TOKEN || '';

export default function () {
  const url = `${BASE_URL}/api/events/${EVENT_SLUG}/submissions/`;
  const params = {
    headers: {
      'Authorization': `Token ${TOKEN}`,
      'Accept': 'application/json',
    },
    tags: { name: 'GetSubmissionsList' },
  };

  const res = http.get(url, params);

  check(res, {
    'status is 200': (r) => r.status === 200,
    'has submissions array': (r) => {
      try {
        const body = JSON.parse(r.body);
        return Array.isArray(body.results) || Array.isArray(body);
      } catch (e) {
        return false;
      }
    },
  });

  sleep(0.5); // Think time between requests
}
