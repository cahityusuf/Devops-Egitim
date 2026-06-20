using Example.Web.Services;
using Microsoft.AspNetCore.Mvc;

namespace Example.Web.Controllers;

[ApiController]
[Route("health")]
public class HealthController : ControllerBase
{
    private readonly IBuildInfoProvider _buildInfoProvider;

    public HealthController(IBuildInfoProvider buildInfoProvider)
    {
        _buildInfoProvider = buildInfoProvider;
    }

    [HttpGet]
    public IActionResult Get()
    {
        var info = _buildInfoProvider.GetBuildInfo();
        return Ok(new { status = "healthy", version = info.Version, machine = info.MachineName });
    }
}
