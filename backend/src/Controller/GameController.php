<?php

namespace App\Controller;

use Symfony\Component\HttpFoundation\BinaryFileResponse;
use Symfony\Component\Routing\Attribute\Route;

final class GameController
{
    #[Route('/', name: 'game', methods: ['GET'])]
    #[Route('/index.html', name: 'game_index', methods: ['GET'])]
    public function __invoke(): BinaryFileResponse
    {
        return new BinaryFileResponse(dirname(__DIR__, 3).'/index.html', headers: [
            'Content-Type' => 'text/html; charset=UTF-8',
            'Cache-Control' => 'public, no-cache',
        ]);
    }
}
