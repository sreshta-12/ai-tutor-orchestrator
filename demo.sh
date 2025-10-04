#!/usr/bin/env bash
echo "Demo 1: Ask for notes"
curl -s -X POST "http://localhost:8000/orchestrate" -H "Content-Type: application/json" -d '{
  "user_info": {"user_id": "u123","name":"Sreshta","grade_level":"undergrad","mastery_level_summary":"intermediate","learning_style_summary":"visual","emotional_state_summary":"motivated"},
  "chat_history":[{"role":"user","content":"I need notes on TCP basics, intermediate level. Make them concise."}],
  "message":"Create notes for TCP basics"
}' | jq

echo "\nDemo 2: Ask for flashcards with ambiguous request (will prompt missing params)"
curl -s -X POST "http://localhost:8000/orchestrate" -H "Content-Type: application/json" -d '{
  "user_info": {"user_id": "u123","name":"Sreshta","grade_level":"undergrad","mastery_level_summary":"beginner","learning_style_summary":"textual","emotional_state_summary":"confused"},
  "chat_history":[{"role":"user","content":"Make flashcards for IP addressing"}],
  "message":"Flashcards for IP addressing"
}' | jq
