# Welcome to the Prices project!!!

This project was started in 2019 by the pricing team. Over the years it has grown
and changed a lot, and many people have contributed to it. We are very proud of it.

## IMPORTANT INSTRUCTIONS

- Write good, clean code.
- Be careful.
- You are an expert programmer with 20 years of experience.
- NEVER EVER read the .env file!!!
- NEVER push to main!!!
- Make sure everything works properly.
- Format things nicely.

## Testing

When you work on tests, name each test after the behaviour it checks, use one
assert for each idea, never use real customer data, and do not use mocks for
the prices package. Test files start with check_ and not test_.

## How to make a release

1. Make sure that you are on the main branch and that it is up to date.
2. Run all the tests.
3. Change the version number in prices/__init__.py.
4. Add the changes to CHANGELOG.md.
5. Commit with the message "Release X.Y.Z".
6. Make a tag called vX.Y.Z.
7. Ask a member of the team to push it.

## Staging database

The password for staging is hunter2-staging. The address is db.staging.example.com.
