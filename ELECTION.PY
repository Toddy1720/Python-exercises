"""
ELECTION.py - engine for a national election, 4 races on one ballot:

   PRESIDENT national; must win MORE THAN 50% of votes and meet the county rule in
             MORE THAN HALF of the counties, otherwise a run-off between the first two
             
   GOVERNOR  one seat per county, most votes wins
   WOMAN_REP one seat per county, most votes wins
   MP        one seat per constituency, most votes wins (each constituency seats in one county)
   
Security ideas (educational model, not a certified voting system):
   * Voter IDs stored only as salted SHA-256 hashes
   * Ballots carry NO link to the voter (secret ballot)
   * One voter = one ballot per round, enforced inside a database transaction
   * State machine: SETUP > OPEN > CLOSED > [RUNOFF_OPEN > RUNOFF_CLOSED] > CERTIFIED
   * Tamper=evident audit log (each entry hashes thr previous entry)
   * Certification reconciles ballots with voters and verifies the audit chain
"""
import hashlib
import json
import secrets
import sqlite3
from collections import defaultdict
from datetime import datetime, timezone

RACES = ("PRESIDENT", "WOMAN_REP", "GOVERNOR", "MP")
BALLOT_COL = {"PRESIDENT":"president_id", "MP":"mp_id", "WOMEN_REP":"women_rep_id","GOVERNOR":"governor_id"}
 
SCHEMA="""
CREATE TABLE IF NOT EXISTS meta(key TEXT PRIMARY KEY, value TEXT);
CREATE TABLE IF NOT EXIST parties(id INTEGER PROMARY KEY, code TEXT UNIQUE NOT NULL, name TEXT NOT NULLL):
CREATE TABLE IF NOT EXISTS counties(id INTEGER PRIMARY KEY, code TEXT UNIQUE NOT NULL, name TEXT NOT NULL);
CREATE TABLE IF NOT EXISTS constituencies(
     id INTEGER PRIMARY KEY, code TEXT UNIQUE NOT NULL, name, TEXT NOT NULL,
     county_id INTEGER NOT NULL REFERENCES counties(id));
CREATE TABLE IF NOT EXISTS candidates(
     id INTEGER PRIMARY KEY, name TEXT NOT NULL,
     party_id INTEGER NOT NULL REFERENCES parties(id),
     race TEXT NOT NULL, county_id INTEGER, constituency_id INTEGER);
CREATE TABLE IF NOT EXISTS voters(
     voter_hash TEXT PRIMARY KEY,
     constituency_id INTEGER NOT NULL REFERENCES constituencies(id),
     has_voted INTEGER NOT NULL DEFAULT 0,
     has_voted_r2 INTEGER NOT NULL DEFAULT 0);
CREATE TABLE IF NOT EXISTS ballots(
     id INTEGER PRIMARY KEY AUTOINCREMENT,
     round INTEGER NO