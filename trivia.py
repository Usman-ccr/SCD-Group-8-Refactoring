#!/usr/bin/env python3

from random import randrange

from player import Player
from question_deck import QuestionDeck


class Game:
    def __init__(self, output=print):
        self._output = output
        self.players = []
        self._current_index = 0
        self.is_getting_out_of_penalty_box = False
        self.deck = QuestionDeck()

    def _say(self, message):
        self._output(message)

    def is_playable(self):
        return self.how_many_players >= 2

    def add(self, player_name):
        self.players.append(Player(player_name))

        self._say(player_name + " was added")
        self._say("They are player number %s" % len(self.players))
        return True

    @property
    def how_many_players(self):
        return len(self.players)

    @property
    def current_player(self):
        return self.players[self._current_index]

    def roll(self, roll):
        player = self.current_player
        self._say("%s is the current player" % player.name)
        self._say("They have rolled a %s" % roll)

        if player.in_penalty_box:
            if roll % 2 != 0:
                self.is_getting_out_of_penalty_box = True

                self._say("%s is getting out of the penalty box" % player.name)
                player.place = player.place + roll
                if player.place > 11:
                    player.place = player.place - 12

                self._say(player.name +
                          '\'s new location is ' +
                          str(player.place))
                self._say("The category is %s" % self._current_category)
                self._ask_question()
            else:
                self._say("%s is not getting out of the penalty box" % player.name)
                self.is_getting_out_of_penalty_box = False
        else:
            player.place = player.place + roll
            if player.place > 11:
                player.place = player.place - 12

            self._say(player.name +
                      '\'s new location is ' +
                      str(player.place))
            self._say("The category is %s" % self._current_category)
            self._ask_question()

    def _ask_question(self):
        self._say(self.deck.next_question(self._current_category))

    @property
    def _current_category(self):
        place = self.current_player.place
        if place == 0: return 'Pop'
        if place == 4: return 'Pop'
        if place == 8: return 'Pop'
        if place == 1: return 'Science'
        if place == 5: return 'Science'
        if place == 9: return 'Science'
        if place == 2: return 'Sports'
        if place == 6: return 'Sports'
        if place == 10: return 'Sports'
        return 'Rock'

    def was_correctly_answered(self):
        player = self.current_player
        if player.in_penalty_box:
            if self.is_getting_out_of_penalty_box:
                self._say('Answer was correct!!!!')
                player.purse += 1
                self._say(player.name +
                          ' now has ' +
                          str(player.purse) +
                          ' Gold Coins.')

                winner = self._did_player_win()
                self._current_index += 1
                if self._current_index == len(self.players): self._current_index = 0

                return winner
            else:
                self._current_index += 1
                if self._current_index == len(self.players): self._current_index = 0
                return True
        else:
            self._say("Answer was corrent!!!!")
            player.purse += 1
            self._say(player.name +
                      ' now has ' +
                      str(player.purse) +
                      ' Gold Coins.')

            winner = self._did_player_win()
            self._current_index += 1
            if self._current_index == len(self.players): self._current_index = 0

            return winner

    def wrong_answer(self):
        player = self.current_player
        self._say('Question was incorrectly answered')
        self._say(player.name + " was sent to the penalty box")
        player.in_penalty_box = True

        self._current_index += 1
        if self._current_index == len(self.players): self._current_index = 0
        return True

    def _did_player_win(self):
        return not (self.current_player.purse == 6)


if __name__ == '__main__':
    not_a_winner = False

    game = Game()

    game.add('Chat')
    game.add('Pet')
    game.add('Sue')

    while True:
        game.roll(randrange(5) + 1)

        if randrange(9) == 7:
            not_a_winner = game.wrong_answer()
        else:
            not_a_winner = game.was_correctly_answered()

        if not not_a_winner: break
