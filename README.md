# Test Render OIDC mounts in a Docker build

Deploy this repo in an OIDC-eligible workspace (Pro or higher) on a Render environment running [the Docker build secret change](https://github.com/renderinc/api/pull/40743). The Blueprint supplies four placeholder provider settings to request the files. The build never prints a token or contacts a provider.

1. In the Render dashboard, choose **New → Blueprint** and select this repository. For a private repo, grant the Render GitHub App access and connect the GitHub account in the workspace you are testing.
2. Apply the Blueprint and open the service's build logs. When repeating the test, use **Manual Deploy → Clear build cache & deploy** so both checks execute again.
3. Look for these two lines:

   ```text
   PASS: four nonempty tokens and GCP credential configuration
   PASS: all five files absent in the next build step
   ```

4. Open the deployed service. Its root page should say `OIDC build checks passed`.

The first step requires all five BuildKit secret IDs and checks the file path inside Google's credential configuration. The next step checks that the mounts are gone. A missing required secret fails the build. A successful deploy verifies file delivery and step isolation. Testing a provider exchange also requires a real identity and trust configuration with that provider.
