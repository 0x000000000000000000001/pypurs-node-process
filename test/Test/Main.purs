module Test.Main where

import Prelude

import Data.Array as Array
import Data.Maybe (Maybe(..), isJust)
import Data.String as String
import Effect (Effect)
import Node.Process as Process
import Test.Assert (assert, assertEqual)

main :: Effect Unit
main = do
  dir <- Process.cwd
  assert (String.length dir > 0)
  args <- Process.argv
  assert (Array.length args >= 1)
  assert (isJust Process.platform)
  Process.setEnv "PYPURS_TEST_VAR" "ok123"
  v1 <- Process.lookupEnv "PYPURS_TEST_VAR"
  assertEqual { actual: v1, expected: Just "ok123" }
  Process.unsetEnv "PYPURS_TEST_VAR"
  v2 <- Process.lookupEnv "PYPURS_TEST_VAR"
  assertEqual { actual: v2, expected: Nothing }
  assert (String.length Process.version > 0)
