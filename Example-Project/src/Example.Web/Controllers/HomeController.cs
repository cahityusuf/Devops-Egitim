using System.Diagnostics;
using Microsoft.AspNetCore.Mvc;
using Example.Web.Models;
using Example.Web.Services;

namespace Example.Web.Controllers;

public class HomeController : Controller
{
    private readonly ILogger<HomeController> _logger;
    private readonly IBuildInfoProvider _buildInfoProvider;

    public HomeController(ILogger<HomeController> logger, IBuildInfoProvider buildInfoProvider)
    {
        _logger = logger;
        _buildInfoProvider = buildInfoProvider;
    }

    public IActionResult Index()
    {
        return View(_buildInfoProvider.GetBuildInfo());
    }

    public IActionResult Privacy()
    {
        return View();
    }

    [ResponseCache(Duration = 0, Location = ResponseCacheLocation.None, NoStore = true)]
    public IActionResult Error()
    {
        return View(new ErrorViewModel { RequestId = Activity.Current?.Id ?? HttpContext.TraceIdentifier });
    }
}
