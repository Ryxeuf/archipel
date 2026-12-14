<?php

namespace App\Controller;

use Symfony\Component\HttpFoundation\Request;
use Symfony\Component\HttpFoundation\Response;
use Symfony\Component\Routing\Attribute\Route;

final class ArchipelPlayController
{
    #[Route('/play', name: 'archipel_play', methods: ['GET'])]
    public function __invoke(Request $request): Response
    {
        $headers = ['Connection: close'];
        $authorization = $request->headers->get('Authorization', '');
        if (preg_match('~^Basic [a-zA-Z0-9+/=]+$~D', $authorization)) {
            $headers[] = 'Authorization: '.$authorization;
        }
        $token = $request->cookies->get('archipel_m1', '');
        if (preg_match('/^[a-zA-Z0-9_-]{32,64}$/D', $token)) {
            $headers[] = 'Cookie: archipel_m1='.$token;
        }
        $context = stream_context_create(['http' => [
            'header' => $headers,
            'ignore_errors' => true,
            'follow_location' => 0,
            'timeout' => 8,
        ]]);
        $body = @file_get_contents('http://m2:8080/', false, $context);
        $upstream = http_get_last_response_headers() ?? [];
        $status = (int) (explode(' ', $upstream[0] ?? '')[1] ?? 0);
        if ($status === 401) {
            return new Response('Invitation requise', 401, ['WWW-Authenticate' => 'Basic realm="Archipel"']);
        }
        if ($body === false || $status !== 200) {
            return new Response('Monde en cours de démarrage. Recharge la page.', 503, ['Retry-After' => '5']);
        }
        $response = new Response($body, 200, ['Cache-Control' => 'private, no-store']);
        foreach ($upstream as $header) {
            if (str_starts_with(strtolower($header), 'set-cookie:')) {
                $response->headers->set('Set-Cookie', trim(substr($header, 11)));
            }
        }
        return $response;
    }
}
